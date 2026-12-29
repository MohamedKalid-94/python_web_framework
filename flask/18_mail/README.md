# Module 18: Flask Mail

Send a contact form message by email.

## Run in practice mode

```bash
pip install Flask-Mail        # inside flask/, venv active
pip freeze > requirements.txt
cd 18_mail
python app.py
```

## Send real email

For Gmail, turn on 2-Step Verification and create an app password.

```bash
export MAIL_USERNAME="you@gmail.com"
read -rs -p "App password: " MAIL_PASSWORD && export MAIL_PASSWORD
export MAIL_TO="you@gmail.com"
export MAIL_SEND=1
python app.py
```

Never commit the password.