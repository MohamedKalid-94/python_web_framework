
"""
=========================================================
Module 18: Flask Mail
Project: ITJobRadar Candidate Portal
File: practice.py
=========================================================
"""

import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_mail import Mail, Message

from werkzeug.utils import secure_filename

from mail_config import MAIL_SETTINGS, ADMIN_EMAIL


# =======================================================
# Application Configuration
# =======================================================

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-key-change-this"
)

app.config.update(MAIL_SETTINGS)

mail = Mail(app)


# =======================================================
# Email Helper Function
# =======================================================

def send_email(subject, recipients, body=None, html=None):

    try:

        message = Message(
            subject=subject,
            recipients=recipients,
            body=body,
            html=html
        )

        mail.send(message)

        app.logger.info(
            "Email successfully sent to %s",
            recipients
        )

        return True

    except Exception:

        app.logger.exception("Email sending failed")

        return False


# =======================================================
# Home
# =======================================================

@app.route("/")
def home():

    return render_template("index.html")


# =======================================================
# Welcome Email
# =======================================================

@app.route("/send-welcome")
def send_welcome():

    recipient = app.config["MAIL_USERNAME"]

    if not recipient:
        flash("Email configuration is missing.", "error")
        return redirect(url_for("home"))

    success = send_email(
        subject="Welcome to ITJobRadar!",
        recipients=[recipient],
        body=render_template(
            "emails/welcome.txt",
            username="Candidate"
        ),
        html=render_template(
            "emails/welcome.html",
            username="Candidate"
        )
    )

    if success:
        flash("Welcome email sent successfully!", "success")
    else:
        flash("Unable to send welcome email.", "error")

    return redirect(url_for("home"))


# =======================================================
# Job Application Confirmation
# =======================================================

@app.route("/send-application")
def send_application():

    recipient = app.config["MAIL_USERNAME"]

    if not recipient:
        flash("Email configuration is missing.", "error")
        return redirect(url_for("home"))

    application = {
        "name": "Mohamed",
        "email": recipient,
        "job_role": "Python Developer",
        "application_id": "ITJR-1001"
    }

    success = send_email(
        subject="Job Application Confirmation - ITJobRadar",
        recipients=[recipient],
        body=render_template(
            "emails/application.txt",
            application=application
        ),
        html=render_template(
            "emails/application.html",
            application=application
        )
    )

    if success:
        flash("Application confirmation email sent!", "success")
    else:
        flash("Application email failed.", "error")

    return redirect(url_for("home"))


# =======================================================
# Contact Form Email
# =======================================================

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("All fields are required.", "error")
            return redirect(url_for("contact"))

        if not ADMIN_EMAIL:
            flash("Admin email is not configured.", "error")
            return redirect(url_for("contact"))

        success = send_email(
            subject="New Contact Enquiry - ITJobRadar",
            recipients=[ADMIN_EMAIL],
            body=render_template(
                "emails/contact.txt",
                name=name,
                email=email,
                message=message
            ),
            html=render_template(
                "emails/contact.html",
                name=name,
                email=email,
                message=message
            )
        )

        if success:
            flash("Your enquiry has been emailed successfully!", "success")
        else:
            flash("Unable to send your enquiry.", "error")

        return redirect(url_for("contact"))

    return render_template("contact.html")


# =======================================================
# Multiple Recipients
# =======================================================

@app.route("/send-bulk-email")
def send_bulk_email():

    recipients = [
        app.config["MAIL_USERNAME"],
        ADMIN_EMAIL
    ]

    recipients = list(filter(None, recipients))

    if not recipients:
        flash("No recipients configured.", "error")
        return redirect(url_for("home"))

    success = send_email(
        subject="ITJobRadar Notification",
        recipients=recipients,
        body="This is a bulk email notification."
    )

    if success:
        flash("Email sent to all recipients!", "success")
    else:
        flash("Bulk email failed.", "error")

    return redirect(url_for("home"))


# =======================================================
# Email with Attachment
# =======================================================

@app.route("/send-attachment")
def send_attachment():

    recipient = app.config["MAIL_USERNAME"]

    if not recipient:
        flash("Email configuration is missing.", "error")
        return redirect(url_for("home"))

    message = Message(
        subject="ITJobRadar - Sample Attachment",
        recipients=[recipient],
        body="Please find the attached sample file."
    )

    file_path = os.path.join(
        app.root_path,
        "uploads",
        "sample.txt"
    )

    if not os.path.isfile(file_path):
        flash("Attachment file not found.", "error")
        return redirect(url_for("home"))

    try:

        with open(file_path, "rb") as file:

            message.attach(
                filename=secure_filename("sample.txt"),
                content_type="text/plain",
                data=file.read()
            )

        mail.send(message)

        flash("Email with attachment sent successfully!", "success")

    except Exception:

        app.logger.exception("Attachment email failed")

        flash("Unable to send attachment email.", "error")

    return redirect(url_for("home"))


# =======================================================
# Test Email
# =======================================================

@app.route("/test-email")
def test_email():

    recipient = app.config["MAIL_USERNAME"]

    if not recipient:
        flash("Email configuration is missing.", "error")
        return redirect(url_for("home"))

    success = send_email(
        subject="Flask Mail Test",
        recipients=[recipient],
        body="Congratulations! Flask-Mail is working."
    )

    if success:
        flash("Test email sent successfully!", "success")
    else:
        flash("Test email failed.", "error")

    return redirect(url_for("home"))


# =======================================================
# Main
# =======================================================

if __name__ == "__main__":

    print("=" * 55)
    print("ITJobRadar - Flask Mail")
    print("=" * 55)

    print("Open: http://127.0.0.1:5001/")

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
