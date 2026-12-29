"""Module 14: redirects and error handling."""

from flask import Flask, abort, redirect, render_template, url_for
from werkzeug.exceptions import HTTPException

app = Flask(__name__)

USERS = {1: "Asha", 2: "Ravi"}


@app.get("/")
def home():
    """Home page."""
    return "<h1>Home</h1>"


@app.get("/old-home")
def old_home():
    """Send visitors to the new address permanently."""
    return redirect(url_for("home"), code=301)


@app.get("/user/<int:user_id>")
def show_user(user_id):
    """Show a user, or stop with 404."""
    if user_id not in USERS:
        abort(404, description="User not found.")
    return f"User: {USERS[user_id]}"


@app.get("/admin")
def admin():
    """Block everyone."""
    abort(403, description="Admins only.")


@app.get("/crash")
def crash():
    """Cause an error on purpose."""
    return str(1 / 0)


@app.errorhandler(HTTPException)
def handle_error(error):
    """Show one friendly page for all HTTP errors, including 500."""
    page = render_template("error.html", error=error)
    return page, error.code


if __name__ == "__main__":
    # Debug is off so that /crash shows the custom 500 page.
    app.run(debug=False)