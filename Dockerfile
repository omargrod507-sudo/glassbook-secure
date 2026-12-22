FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*
WORKDIR /app
RUN groupadd -r glassbook && useradd -r -g glassbook glassbook && mkdir /data && chown glassbook:glassbook /data
COPY requirements.lock .
RUN pip install --no-cache-dir --require-hashes --only-binary=:all: -r requirements.lock
COPY app.py .
COPY templates templates
COPY static static
USER glassbook
ENV DATABASE=/data/glassbook.db
EXPOSE 10000
CMD ["gunicorn","--bind","0.0.0.0:10000","--workers","2","app:create_app()"]
