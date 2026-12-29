# Module 22: Flask Configuration

Keep settings and secrets outside the code.

## Run

```bash
pip install python-dotenv         # inside flask/, venv active
pip freeze > requirements.txt
cd 22_configuration
cp .env.example .env
python app.py
```

## Test production mode

```bash
SECRET_KEY= APP_ENV=production python app.py
```

It stops with "SECRET_KEY is required."

## Create a key

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```