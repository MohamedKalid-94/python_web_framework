"""Module 13: keep user data between requests with sessions."""

import os
import secrets
from datetime import timedelta

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)

# The secret key signs the session cookie. Never commit a real key.
# The random fallback is for practice: a restart ends all sessions.
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY") or secrets.token_hex(32)
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(minutes=10)


@app.get("/")
def home():
    """Show the visitor's name and visit count."""
    if "username" in session:
        session["visits"] = session.get("visits", 0) + 1

    return render_template("index.html")


# Sessions demo only. Real login also needs a password check.
@app.post("/login")
def login():
    """Store the name in the session."""
    username = request.form.get("username", "").strip()

    if username:
        session.clear()
        session.permanent = True  # use the lifetime set above
        session["username"] = username

    return redirect(url_for("home"))


@app.post("/logout")
def logout():
    """Remove all session data."""
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)