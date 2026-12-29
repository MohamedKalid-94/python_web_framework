# Module 19: Flask-WTF

Build validated forms with CSRF protection.

## Run

```bash
pip install Flask-WTF email-validator     # inside flask/, venv active
pip freeze > requirements.txt
cd 19_wtf
python app.py
```

## Expected output

Valid details show a welcome message. Invalid fields show errors under
them.