import os, sqlite3, secrets, logging, time, hmac
from contextlib import contextmanager
from datetime import datetime, timezone
from flask import Flask, request, session, redirect, url_for, render_template, abort, g
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError, VerificationError
from werkzeug.middleware.proxy_fix import ProxyFix

ph = PasswordHasher()

def create_app(config=None):
    app = Flask(__name__)
    app.config.update(SECRET_KEY=os.environ.get('SECRET_KEY'), DATABASE=os.environ.get('DATABASE','glassbook.db'), SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SECURE=True, SESSION_COOKIE_SAMESITE='Lax', PERMANENT_SESSION_LIFETIME=900, MAX_CONTENT_LENGTH=16384)
    if config: app.config.update(config)
    if not app.config['SECRET_KEY']: raise RuntimeError('Configure SECRET_KEY')
    if os.environ.get('TRUST_PROXY') == '1': app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_for=1)
    logging.basicConfig(level=logging.INFO)
    dummy = ph.hash(secrets.token_urlsafe(32))

    @contextmanager
    def db():
        conn = sqlite3.connect(app.config['DATABASE'], timeout=10)
        conn.row_factory = sqlite3.Row
        conn.execute('PRAGMA foreign_keys=ON')
        try:
            with conn: yield conn
        finally: conn.close()

    with db() as c:
        c.executescript('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, password TEXT NOT NULL, role TEXT NOT NULL CHECK(role IN ('client','admin')));
        CREATE TABLE IF NOT EXISTS bookings(id INTEGER PRIMARY KEY, owner INTEGER NOT NULL REFERENCES users(id), service TEXT NOT NULL, slot TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Pendiente');
        CREATE TABLE IF NOT EXISTS attempts(key TEXT PRIMARY KEY, count INTEGER NOT NULL, expires INTEGER NOT NULL);
        CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, uid INTEGER NOT NULL REFERENCES users(id), expires INTEGER NOT NULL);''')
        for name, role, env in [('cliente_demo','client','CLIENT_PASSWORD'),('admin_demo','admin','ADMIN_PASSWORD'),('cliente_dos','client','SECOND_PASSWORD')]:
            password = os.environ.get(env)
            if password and len(password) >= 12:
                c.execute('INSERT OR IGNORE INTO users(username,password,role) VALUES(?,?,?)',(name,ph.hash(password),role))

    def event(name):
        app.logger.info('security_event=%s',name)

    @app.before_request
    def protect():
        g.user = None
        token = session.get('sid')
        if token:
            with db() as c:
                g.user = c.execute('SELECT users.id,username,role FROM users JOIN sessions ON users.id=sessions.uid WHERE token=? AND expires>?',(token,int(time.time()))).fetchone()
            if not g.user: session.clear()
        if request.method == 'POST':
            supplied = request.form.get('csrf','')
            expected = session.get('csrf','')
            if not expected or not hmac.compare_digest(expected,supplied):
                event('csrf_rejected'); abort(400)

    @app.context_processor
    def csrf_context():
        if 'csrf' not in session: session['csrf'] = secrets.token_urlsafe(32)
        return {'csrf':session['csrf']}

    @app.after_request
    def headers(response):
        response.headers['Content-Security-Policy'] = "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['Referrer-Policy'] = 'no-referrer'
        response.headers['Strict-Transport-Security'] = 'max-age=31536000'
        response.headers['Cache-Control'] = 'no-store'
        return response

    @app.get('/health')
    def health():
        with db() as c: c.execute('SELECT 1').fetchone()
        return {'status':'ok'}

    @app.route('/login', methods=['GET','POST'])
    def login():
        if request.method == 'GET': return render_template('login.html')
        name = request.form.get('username','').strip().lower()[:80]
        password = request.form.get('password','')
        now = int(time.time())
        key = request.remote_addr or 'unknown'
        with db() as c:
            c.execute('DELETE FROM attempts WHERE expires<=?',(now,))
            c.execute('INSERT INTO attempts VALUES(?,1,?) ON CONFLICT(key) DO UPDATE SET count=count+1',(key,now+60))
            count = c.execute('SELECT count FROM attempts WHERE key=?',(key,)).fetchone()[0]
            user = c.execute('SELECT * FROM users WHERE username=?',(name,)).fetchone()
        if count > 5:
            event('login_rate_limited'); return render_template('login.html',error='Demasiados intentos. Espere un minuto.'),429
        try: valid = len(password)<=256 and ph.verify(user['password'] if user else dummy,password)
        except (VerifyMismatchError,InvalidHashError,VerificationError): valid = False
        if not user or not valid:
            event('login_failed'); return render_template('login.html',error='Credenciales incorrectas.'),401
        sid = secrets.token_urlsafe(32)
        with db() as c:
            c.execute('DELETE FROM sessions WHERE expires<=? OR token=?',(now,session.get('sid','')))
            c.execute('INSERT INTO sessions VALUES(?,?,?)',(sid,user['id'],now+900))
        session.clear(); session['sid']=sid; session.permanent=True
        event('login_success'); return redirect(url_for('index'))

    @app.post('/logout')
    def logout():
        with db() as c: c.execute('DELETE FROM sessions WHERE token=?',(session.get('sid',''),))
        session.clear(); event('logout'); return redirect(url_for('login'))

    @app.get('/')
    def index():
        if not g.user: return redirect(url_for('login'))
        with db() as c:
            if g.user['role']=='admin': rows=c.execute('SELECT * FROM bookings ORDER BY slot').fetchall()
            else: rows=c.execute('SELECT * FROM bookings WHERE owner=? ORDER BY slot',(g.user['id'],)).fetchall()
        return render_template('index.html',rows=rows)

    @app.post('/bookings')
    def create_booking():
        if not g.user: abort(401)
        service=request.form.get('service',''); slot=request.form.get('slot','')
        if service not in ('Grabación vocal','Producción musical','Grabación instrumental'): abort(400)
        try: date=datetime.strptime(slot,'%Y-%m-%dT%H:%M').replace(tzinfo=timezone.utc)
        except ValueError: abort(400)
        if date<=datetime.now(timezone.utc): abort(400)
        with db() as c: c.execute('INSERT INTO bookings(owner,service,slot) VALUES(?,?,?)',(g.user['id'],service,slot))
        event('booking_created'); return redirect(url_for('index'))

    @app.post('/bookings/<int:bid>/cancel')
    def cancel(bid):
        if not g.user: abort(401)
        with db() as c:
            if g.user['role']=='admin': result=c.execute("UPDATE bookings SET status='Cancelada' WHERE id=?",(bid,))
            else: result=c.execute("UPDATE bookings SET status='Cancelada' WHERE id=? AND owner=?",(bid,g.user['id']))
            if not result.rowcount: event('object_access_denied'); abort(404)
        event('booking_cancelled'); return redirect(url_for('index'))

    @app.errorhandler(400)
    @app.errorhandler(401)
    @app.errorhandler(404)
    @app.errorhandler(413)
    @app.errorhandler(500)
    def error(e): return 'Solicitud no disponible.', e.code
    return app
