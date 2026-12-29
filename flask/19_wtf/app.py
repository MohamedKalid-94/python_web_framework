"""Module 19: forms with Flask-WTF."""

import os
import secrets

from flask import Flask, flash, redirect, render_template, url_for

from forms import RegisterForm

app = Flask(__name__)
# Needed for the CSRF token.
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY") or secrets.token_hex(32)


@app.route("/", methods=["GET", "POST"])
def register():
    """Show the form, and process it when it is valid."""
    form = RegisterForm()

    # True only for a submitted form that passes every check.
    if form.validate_on_submit():
        flash(f"Welcome, {form.name.data}!")
        return redirect(url_for("register"))

    return render_template("register.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)