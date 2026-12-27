"""
=========================================================
Module 13: Flask Sessions
Project: ITJobRadar Login and Dashboard
=========================================================
"""

import os
from datetime import timedelta

from flask import (
    Flask,
    request,
    session,
    redirect,
    url_for,
    render_template_string
)
app = Flask(__name__)

# Development fallback only.
# Set FLASK_SECRET_KEY in your environment for real use.
app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-key-change-this"
)

app.config.update(
    PERMANENT_SESSION_LIFETIME=timedelta(minutes=30),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=False,  # Local HTTP practice only
    SESSION_COOKIE_SAMESITE="Lax"
)

# -------------------------------------------------------
# 1. Home Page
# -------------------------------------------------------
@app.route("/")
def home():
    username = session.get("username")
    if username:
        return redirect(url_for("dashboard"))
    return render_template_string("""
        <h1>ITJobRadar</h1>
        <p>Discover. Apply. Grow.</p>
        <h2>Login</h2>
        <form action="/login" method="POST">
            <input
                type="text"
                name="username"
                placeholder="Enter username"
                required
            >
            <br><br>
            <button type="submit">Login</button>
        </form>
    """)

# -------------------------------------------------------
# 2. Login
# -------------------------------------------------------
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    if not username:
        return "Username is required", 400
    # Clear any previous session data.
    session.clear()
    # Create new session values.
    session["username"] = username
    session["role"] = "Candidate"
    session["logged_in"] = True
    # Make this a permanent session.
    session.permanent = True
    return redirect(url_for("dashboard"))

# -------------------------------------------------------
# 3. Protected Dashboard
# -------------------------------------------------------
@app.route("/dashboard")
def dashboard():
    if not session.get("logged_in"):
        return redirect(url_for("home"))
    username = session.get("username")
    role = session.get("role")
    return render_template_string("""
        <h1>ITJobRadar Dashboard</h1>
        <h2>Welcome, {{ username }}!</h2>
        <p>Your role: {{ role }}</p>
        <hr>
        <ul>
            <li><a href="/profile">View Session Profile</a></li>
            <li><a href="/update-role">Update Role</a></li>
            <li><a href="/remove-role">Remove Role</a></li>
            <li><a href="/session-info">View Session Information</a></li>
            <li><a href="/logout">Logout</a></li>
        </ul>
    """, username=username, role=role)

# -------------------------------------------------------
# 4. Read Session Values
# -------------------------------------------------------
@app.route("/profile")
def profile():
    if not session.get("logged_in"):
        return redirect(url_for("home"))
    return {
        "username": session.get("username"),
        "role": session.get("role"),
        "logged_in": session.get("logged_in")
    }

# -------------------------------------------------------
# 5. Update Session Value
# -------------------------------------------------------
@app.route("/update-role")
def update_role():
    if not session.get("logged_in"):
        return redirect(url_for("home"))
    session["role"] = "Senior Developer"
    return redirect(url_for("dashboard"))

# -------------------------------------------------------
# 6. Remove Individual Session Value
# -------------------------------------------------------
@app.route("/remove-role")
def remove_role():
    if not session.get("logged_in"):
        return redirect(url_for("home"))
    session.pop("role", None)
    return {
        "message": "Role removed from session",
        "remaining_session": dict(session)
    }

# -------------------------------------------------------
# 7. Display Session Information
# -------------------------------------------------------
@app.route("/session-info")
def session_info():
    return {
        "session_data": dict(session),
        "permanent": session.permanent
    }

# -------------------------------------------------------
# 8. Logout
# -------------------------------------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("ITJobRadar - Flask Session Practice")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")
    app.run(host="127.0.0.1",port=5001,debug=True)