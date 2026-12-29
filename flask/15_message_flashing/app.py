"""Module 15: one-time messages with flash()."""

import os
import secrets

from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
# Flash messages are stored in the session, so a key is required.
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY") or secrets.token_hex(32)


@app.get("/")
def home():
    """Home page."""
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Demo login that reports success or failure."""
    if request.method == "POST":
        # Practice values only. Real apps store hashed passwords.
        is_valid = (
            request.form.get("username") == "admin"
            and request.form.get("password") == "demo123"
        )

        if is_valid:
            flash("You logged in successfully.", "success")
            return redirect(url_for("home"))

        flash("Wrong username or password.", "error")

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)