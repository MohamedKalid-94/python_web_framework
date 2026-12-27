
"""
=========================================================
Module 15: Flask Message Flashing
Project: ITJobRadar Notification System
=========================================================
"""

import os

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-key-change-this"
)

# Demo-only in-memory users.
# Real applications should use a database and password hashing.
users = {}


# -------------------------------------------------------
# 1. Home Page
# -------------------------------------------------------

@app.route("/")
def home():

    return render_template("index.html")


# -------------------------------------------------------
# 2. Registration
# -------------------------------------------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        if not username or not email or not password:

            flash(
                "All fields are required.",
                "error"
            )

            return redirect(url_for("register"))

        if username in users:

            flash(
                "Username already exists.",
                "warning"
            )

            return redirect(url_for("register"))

        # Demo only: never store plaintext passwords in real applications.
        users[username] = {
            "email": email,
            "password": password
        }

        flash(
            "Registration completed successfully! Please log in.",
            "success"
        )

        return redirect(url_for("login"))

    return render_template("register.html")


# -------------------------------------------------------
# 3. Login
# -------------------------------------------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = users.get(username)

        if user and user["password"] == password:

            session.clear()
            session["username"] = username

            flash(
                "Login successful! Welcome to ITJobRadar.",
                "success"
            )

            return redirect(url_for("dashboard"))

        flash(
            "Invalid username or password.",
            "error"
        )

        return redirect(url_for("login"))

    return render_template("login.html")


# -------------------------------------------------------
# 4. Dashboard
# -------------------------------------------------------

@app.route("/dashboard")
def dashboard():

    if "username" not in session:

        flash(
            "Please log in to access your dashboard.",
            "warning"
        )

        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


# -------------------------------------------------------
# 5. Job Application
# -------------------------------------------------------

@app.route("/application", methods=["GET", "POST"])
def application():

    if "username" not in session:

        flash(
            "Please log in before applying for a job.",
            "warning"
        )

        return redirect(url_for("login"))

    if request.method == "POST":

        job_role = request.form.get("job_role", "").strip()

        if not job_role:

            flash(
                "Please select a job role.",
                "error"
            )

            return redirect(url_for("application"))

        flash(
            f"Your application for {job_role} was submitted successfully!",
            "success"
        )

        return redirect(url_for("dashboard"))

    return render_template("application.html")


# -------------------------------------------------------
# 6. Logout
# -------------------------------------------------------

@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have been logged out successfully.",
        "info"
    )

    return redirect(url_for("home"))


# -------------------------------------------------------
# 7. Flash Message Demonstration
# -------------------------------------------------------

@app.route("/test-messages")
def test_messages():

    flash("Operation completed successfully!", "success")
    flash("Please review your profile.", "warning")
    flash("Welcome to ITJobRadar.", "info")
    flash("Something needs your attention.", "error")

    return redirect(url_for("home"))


# -------------------------------------------------------
# Main
# -------------------------------------------------------

if __name__ == "__main__":

    print("=" * 55)
    print("ITJobRadar - Flask Message Flashing")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
