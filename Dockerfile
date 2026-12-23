FROM python:3.12-alpine
LABEL org.opencontainers.image.source="https://github.com/omargrod507-sudo/glassbook-secure"
WORKDIR /app
RUN apk upgrade --no-cache && addgroup -S glassbook && adduser -S -G glassbook glassbook && mkdir /data && chown glassbook:glassbook /data
COPY requirements.lock .
RUN pip install --no-cache-dir --require-hashes --only-binary=:all: -r requirements.lock
COPY app.py .
COPY templates templates
COPY static static
USER glassbook
ENV DATABASE=/data/glassbook.db
EXPOSE 10000
CMD ["gunicorn","--bind","0.0.0.0:10000","--workers","2","app:create_app()"]

