
"""
=========================================================
Module 19: Flask-WTF
Project: ITJobRadar Candidate Portal
File: practice.py
=========================================================
"""

import os

from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    flash,
    session
)

from forms import (
    RegistrationForm,
    JobApplicationForm,
    ContactForm,
    LoginForm
)


app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-key-change-this"
)


# =======================================================
# Home
# =======================================================

@app.route("/")
def home():

    return render_template("index.html")


# =======================================================
# Registration
# =======================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    form = RegistrationForm()

    if form.validate_on_submit():

        username = form.username.data
        email = form.email.data

        # Demo only: do not store passwords in session.
        session["registered_username"] = username
        session["registered_email"] = email

        flash(
            "Registration form validated successfully!",
            "success"
        )

        return redirect(url_for("success"))

    return render_template(
        "register.html",
        form=form,
        page_title="Create Account"
    )


# =======================================================
# Job Application
# =======================================================

@app.route("/application", methods=["GET", "POST"])
def application():

    form = JobApplicationForm()

    if form.validate_on_submit():

        application_data = {

            "full_name": form.full_name.data,
            "email": form.email.data,
            "phone": form.phone.data,
            "job_role": form.job_role.data,
            "experience_type": form.experience_type.data,
            "experience_years": form.experience_years.data,
            "skills": form.skills.data

        }

        session["application_data"] = application_data

        flash(
            "Your job application form is valid!",
            "success"
        )

        return redirect(url_for("success"))

    return render_template(
        "application.html",
        form=form
    )


# =======================================================
# Contact Form
# =======================================================

@app.route("/contact", methods=["GET", "POST"])
def contact():

    form = ContactForm()

    if form.validate_on_submit():

        name = form.name.data
        email = form.email.data
        message = form.message.data

        app.logger.info(
            "Contact form submitted by %s (%s)",
            name,
            email
        )

        flash(
            "Contact form validated successfully!",
            "success"
        )

        return redirect(url_for("home"))

    return render_template(
        "contact.html",
        form=form,
        page_title="Contact Form"
    )


# =======================================================
# Login
# =======================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        flash(
            "Login form validation successful. Authentication is not implemented in this demo.",
            "info"
        )

        return redirect(url_for("home"))

    return render_template(
        "login.html",
        form=form,
        page_title="Login"
    )


# =======================================================
# Success
# =======================================================

@app.route("/success")
def success():

    username = session.get("registered_username")

    application_data = session.get("application_data")

    return render_template(
        "success.html",
        username=username,
        application_data=application_data
    )


# =======================================================
# Main
# =======================================================

if __name__ == "__main__":

    print("=" * 55)
    print("ITJobRadar - Flask-WTF")
    print("=" * 55)

    print("Open: http://127.0.0.1:5001/")

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
