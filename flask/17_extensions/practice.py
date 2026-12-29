
"""
=========================================================
Module 17: Flask Extensions
Project: ITJobRadar Job Portal
File: practice.py
=========================================================
"""

import os

from flask import Flask,render_template,redirect,url_for,flash,jsonify
from flask_login import login_user,logout_user,login_required,current_user
from flask_mail import Message
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from extensions import db,login_manager,migrate,mail,cors,csrf
from models import User
from forms import RegistrationForm,LoginForm

# -------------------------------------------------------
# Application Factory
# -------------------------------------------------------
def create_app():
    app = Flask(__name__)

# ---------------------------------------------------
# Application Configuration
# ---------------------------------------------------

    app.config["SECRET_KEY"] = os.environ.get(
        "FLASK_SECRET_KEY","local-development-key-change-this"
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "sqlite:///" + os.path.join(app.instance_path,
            "itjobradar.db"
        )
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# ---------------------------------------------------
# Email Configuration
# ---------------------------------------------------

    app.config["MAIL_SERVER"] = os.environ.get(
        "MAIL_SERVER","localhost")

    app.config["MAIL_PORT"] = int(
        os.environ.get("MAIL_PORT", "1025")
    )

    app.config["MAIL_USE_TLS"] = (
        os.environ.get("MAIL_USE_TLS",
            "false").lower() == "true"
    )

    app.config["MAIL_USERNAME"] = os.environ.get(
        "MAIL_USERNAME"
    )

    app.config["MAIL_PASSWORD"] = os.environ.get(
        "MAIL_PASSWORD"
    )

    app.config["MAIL_DEFAULT_SENDER"] = os.environ.get(
        "MAIL_DEFAULT_SENDER"
    )

    # Ensure instance directory exists
    os.makedirs(app.instance_path,exist_ok=True)

# ---------------------------------------------------
# Initialize Extensions
# ---------------------------------------------------
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "login"
    migrate.init_app(app, db)
    mail.init_app(app)

    cors.init_app(app,
        resources={r"/api/*": {"origins": ["http://localhost:3000"]}})
    csrf.init_app(app)

# ---------------------------------------------------
# User Loader
# ---------------------------------------------------
    @login_manager.user_loader
    def load_user(user_id):
        try:
            return db.session.get(User,int(user_id))
        except (ValueError, TypeError):
            return None

# ---------------------------------------------------
# Home
# ---------------------------------------------------
    @app.route("/")
    def home():
        return render_template("index.html")

# ---------------------------------------------------
# Registration
# ---------------------------------------------------
    @app.route("/register",methods=["GET", "POST"])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for("dashboard"))
        form = RegistrationForm()
        if form.validate_on_submit():
            username = form.username.data.strip()
            email = form.email.data.strip().lower()
            existing_user = User.query.filter(
                or_(
                    User.username == username,
                    User.email == email)).first()

            if existing_user:
                flash("Username or email already exists.","error")
                return render_template("register.html",form=form)

            user = User(username=username,email=email)
            user.set_password(form.password.data)

            try:
                db.session.add(user)
                db.session.commit()
                flash("Registration successful. Please log in.","success")
                return redirect(url_for("login"))
            except IntegrityError:
                db.session.rollback()
                flash("Username or email already exists.","error")

        return render_template("register.html",form=form)

# ---------------------------------------------------
# Login
# ---------------------------------------------------
    @app.route("/login",methods=["GET", "POST"])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for("dashboard"))

        form = LoginForm()
        if form.validate_on_submit():
            user = User.query.filter_by(
                username=form.username.data.strip()
            ).first()

            if (user and user.check_password(form.password.data)):
                login_user(user)
                flash("Login successful!","success")
                return redirect(url_for("dashboard"))
            flash("Invalid username or password.","error")
        return render_template("login.html",form=form)

# ---------------------------------------------------
# Dashboard
# ---------------------------------------------------
    @app.route("/dashboard")
    @login_required
    def dashboard():
        return render_template("dashboard.html",
            username=current_user.username,
            email=current_user.email
        )

# ---------------------------------------------------
# Logout
# ---------------------------------------------------
    @app.route("/logout",methods=["POST"])
    @login_required
    def logout():
        logout_user()
        flash("You have been logged out.","info")
        return redirect(url_for("home"))

# ---------------------------------------------------
# API Endpoint
# ---------------------------------------------------
    @app.route("/api/status")
    def api_status():
        return jsonify({
            "application": "ITJobRadar",
            "status": "running",
            "message": "Flask extensions practice API"
        })

# ---------------------------------------------------
# Email Test
# ---------------------------------------------------
    @app.route("/send-test-email",methods=["POST"])
    @login_required
    def send_test_email():
        if not app.config.get("MAIL_DEFAULT_SENDER"):
            flash("Email sender is not configured.","warning")
            return redirect(url_for("dashboard"))

        try:
            message = Message(subject="Welcome to ITJobRadar",
                recipients=[current_user.email],
                body=(
                    f"Hello {current_user.username},\n\n"
                    "This is a test email from ITJobRadar."
                )
            )
            mail.send(message)
            flash("Test email sent successfully.","success")
        except Exception:
            app.logger.exception("Email sending failed")

            flash(
                "Unable to send the email. "
                "Check the mail configuration.",
                "error"
            )
        return redirect(url_for("dashboard"))
    return app

# -------------------------------------------------------
# Create Application
# -------------------------------------------------------
app = create_app()

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("ITJobRadar - Flask Extensions")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")
    app.run(host="127.0.0.1",port=5001,debug=True)