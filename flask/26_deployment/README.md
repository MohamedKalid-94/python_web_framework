# Module 26: Deployment

Run Flask with a production server.

## Windows: Waitress

```bash
pip install waitress          # inside flask/, venv active
cd 26_deployment
waitress-serve --listen=127.0.0.1:8000 app:app
```

## Linux or macOS: Gunicorn

```bash
pip install gunicorn
gunicorn --workers 2 --bind 127.0.0.1:8000 app:app
```

Gunicorn does not run natively on Windows.

## Docker

```bash
docker build -t flask-demo .
docker run --rm -p 8000:8000 flask-demo
```

## Check

```bash
curl http://127.0.0.1:8000/health
```

Expected: `{"status":"ok"}`