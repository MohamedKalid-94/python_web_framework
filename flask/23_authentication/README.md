# Module 23: Authentication

Register, log in and protect a page.

## Run

```bash
pip install Flask-Login Flask-SQLAlchemy Flask-WTF    # venv active
pip freeze > requirements.txt
cd 23_authentication
python app.py
```

## Expected output

`/dashboard` redirects to login. Register, log in and the dashboard
opens. Logout protects it again.