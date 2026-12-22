import re,secrets
import pytest
from app import create_app

@pytest.fixture
def app(tmp_path,monkeypatch):
    passwords={k:secrets.token_urlsafe(20) for k in ('CLIENT_PASSWORD','ADMIN_PASSWORD','SECOND_PASSWORD')}
    for k,v in passwords.items(): monkeypatch.setenv(k,v)
    a=create_app({'TESTING':True,'SECRET_KEY':secrets.token_hex(32),'DATABASE':str(tmp_path/'test.db')})
    a.passwords=passwords
    return a

def csrf(c,path='/login'):
    return re.search(r'name="csrf" value="([^"]+)"',c.get(path).text)[1]

def login(c,a,name='cliente_demo',key='CLIENT_PASSWORD'):
    return c.post('/login',data={'csrf':csrf(c),'username':name,'password':a.passwords[key]})

def test_health(app):
    r=app.test_client().get('/health'); assert r.json=={'status':'ok'}; assert r.headers['X-Frame-Options']=='DENY'

def test_login_logout(app):
    c=app.test_client(); r=login(c,app); assert r.status_code==302
    assert 'HttpOnly' in r.headers['Set-Cookie'] and 'Secure' in r.headers['Set-Cookie']
    assert c.get('/').status_code==200
    assert c.post('/logout',data={'csrf':csrf(c,'/')}).status_code==302
    assert c.get('/').status_code==302

def test_csrf(app):
    assert app.test_client().post('/login').status_code==400

def test_rate_limit(app):
    c=app.test_client(); token=csrf(c)
    for _ in range(5): assert c.post('/login',data={'csrf':token,'username':'fake','password':'wrong'}).status_code==401
    assert c.post('/login',data={'csrf':token,'username':'fake','password':'wrong'}).status_code==429

def test_object_access(app):
    c=app.test_client(); login(c,app)
    assert c.post('/bookings',data={'csrf':csrf(c,'/'),'service':'Grabación vocal','slot':'2099-01-01T12:00'}).status_code==302
    other=app.test_client(); login(other,app,'cliente_dos','SECOND_PASSWORD')
    assert '2099-01-01' not in other.get('/').text
    assert other.post('/bookings/1/cancel',data={'csrf':csrf(other,'/')}).status_code==404
    admin=app.test_client(); login(admin,app,'admin_demo','ADMIN_PASSWORD')
    assert '2099-01-01' in admin.get('/').text
    assert admin.post('/bookings/1/cancel',data={'csrf':csrf(admin,'/')}).status_code==302

def test_injection(app):
    c=app.test_client(); assert c.post('/login',data={'csrf':csrf(c),'username':"' OR 1=1 --",'password':'wrong'}).status_code==401
