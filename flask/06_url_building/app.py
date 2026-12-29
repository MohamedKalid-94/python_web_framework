"""Module 06: URL building with url_for()."""

from flask import Flask, redirect, url_for
from markupsafe import escape

app = Flask(__name__)


@app.route("/")
def home():
    """Show links built from function names, not typed URLs."""
    admin_url = url_for("admin")
    user_url = url_for("show_user", username="kalid")

    return (
        f'<a href="{admin_url}">Admin</a><br>'
        f'<a href="{user_url}">My profile</a>'
    )


@app.route("/admin")
def admin():
    """Admin page."""
    return "Hello Admin"


@app.route("/user/<username>")
def show_user(username):
    """User page."""
    return f"Hello {escape(username)}"


@app.route("/login/<name>")
def login(name):
    """Send each person to the right page."""
    # Routing demo only. This is not real authentication.
    if name == "admin":
        return redirect(url_for("admin"))
    return redirect(url_for("show_user", username=name))


if __name__ == "__main__":
    # A request context lets url_for() work without a running server.
    with app.test_request_context():
        print(url_for("home"))
        print(url_for("show_user", username="Mohamed Kalid"))
        print(url_for("admin", page=2))
        print(url_for("admin", _external=True))

    app.run(debug=True)