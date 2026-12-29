"""Module 23: register, login and logout."""

import os
import secrets
from urllib.parse import urlsplit

from flask import Flask, flash, redirect, render_template, request, url_for
from flask_login import (
    LoginManager, current_user, login_required, login_user, logout_user,
)
from flask_wtf import CSRFProtect

from models import User, db

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY") or secrets.token_hex(32)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"

db.init_app(app)
CSRFProtect(app)  # every POST form now needs a token
login_manager = LoginManager(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    """Fetch the logged-in user for each request."""
    return db.session.get(User, int(user_id))


def find_user(username):
    """Return the user with this name, or None."""
    query = db.select(User).where(User.username == username)
    return db.session.execute(query).scalar_one_or_none()


def is_safe_path(target):
    """Allow only paths inside this site."""
    if not target or "\\" in target or target.startswith("//"):
        return False
    parts = urlsplit(target)
    return not parts.scheme and not parts.netloc and target.startswith("/")


@app.get("/")
def home():
    """Send visitors to the dashboard."""
    return redirect(url_for("dashboard"))


@app.route("/register", methods=["GET", "POST"])
def register():
    """Create an account."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not 3 <= len(username) <= 50 or len(password) < 8:
            flash("Username: 3-50 characters. Password: at least 8.")
        elif find_user(username):
            flash("That username is taken.")
        else:
            user = User(username=username)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            flash("Account created. Please log in.")
            return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Check the password and start a session."""
    if request.method == "POST":
        user = find_user(request.form.get("username", "").strip())

        if user and user.check_password(request.form.get("password", "")):
            login_user(user)
            target = request.args.get("next")
            if not is_safe_path(target):
                target = url_for("dashboard")
            return redirect(target)

        # Same message either way, so login doesn't reveal usernames.
        flash("Wrong username or password.")

    return render_template("login.html")


@app.get("/dashboard")
@login_required
def dashboard():
    """A page only logged-in users can see."""
    return render_template("dashboard.html", name=current_user.username)


@app.post("/logout")
@login_required
def logout():
    """End the session."""
    logout_user()
    return redirect(url_for("login"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)