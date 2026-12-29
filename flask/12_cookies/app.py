"""Module 12: create, read and delete cookies."""

from flask import (
    Flask, make_response, redirect, render_template, request, url_for,
)

app = Flask(__name__)


@app.get("/")
def home():
    """Read the cookie, if the browser sent one."""
    username = request.cookies.get("username")
    return render_template("index.html", username=username)


@app.post("/set")
def set_cookie():
    """Save the name in a cookie."""
    username = request.form.get("username", "").strip()
    response = make_response(redirect(url_for("home")))

    if username:
        response.set_cookie(
            "username",
            username,
            max_age=60 * 60,  # one hour, in seconds
            httponly=True,  # JavaScript cannot read it
            samesite="Lax",  # limits cross-site sending
            # Add secure=True on a real HTTPS site.
        )

    return response


@app.post("/delete")
def delete_cookie():
    """Remove the cookie."""
    response = make_response(redirect(url_for("home")))
    response.delete_cookie("username")
    return response


if __name__ == "__main__":
    app.run(debug=True)