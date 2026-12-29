"""Module 18: send email with Flask-Mail."""

import os

from flask import Flask, render_template, request
from flask_mail import Mail, Message

app = Flask(__name__)

# Settings come from environment variables, never from the code.
app.config.update(
    MAIL_SERVER=os.getenv("MAIL_SERVER", "smtp.gmail.com"),
    MAIL_PORT=int(os.getenv("MAIL_PORT", "587")),
    MAIL_USE_TLS=True,
    MAIL_USERNAME=os.getenv("MAIL_USERNAME"),
    MAIL_PASSWORD=os.getenv("MAIL_PASSWORD"),
    MAIL_DEFAULT_SENDER=os.getenv("MAIL_USERNAME", "demo@example.com"),
    # Safe by default: nothing is sent unless MAIL_SEND=1.
    MAIL_SUPPRESS_SEND=os.getenv("MAIL_SEND", "0") != "1",
)

mail = Mail(app)

# A fixed recipient stops strangers using your app to email others.
RECIPIENT = os.getenv("MAIL_TO", "owner@example.com")


@app.get("/")
def home():
    """Show the contact form."""
    return render_template("index.html")


@app.post("/send")
def send():
    """Email the submitted message to the site owner."""
    text = request.form.get("message", "").strip()

    if not text:
        return render_template("index.html", status="Write a message."), 400

    message = Message(subject="New contact message", recipients=[RECIPIENT])
    message.body = text

    try:
        mail.send(message)
    except OSError:
        # SMTP and network errors are both kinds of OSError.
        app.logger.exception("Could not send email")
        return render_template("index.html", status="Sending failed."), 502

    if app.config["MAIL_SUPPRESS_SEND"]:
        status = "Practice mode: no email was sent."
    else:
        status = "Email sent."

    return render_template("index.html", status=status)


if __name__ == "__main__":
    app.run(debug=True)