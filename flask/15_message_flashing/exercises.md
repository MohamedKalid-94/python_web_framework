
"""
=========================================================
Module 15: Flask Message Flashing
Practical Exercises
=========================================================
"""

import os

from flask import (
    Flask,
    flash,
    redirect,
    url_for,
    render_template_string,
    get_flashed_messages
)

app = Flask(__name__)

app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-exercise-key-change-this"
)


# -------------------------------------------------------
# Exercise 1: Basic Flash Message
# -------------------------------------------------------

@app.route("/exercise1")
def exercise1():

    flash("Welcome to Flask!", "success")

    return redirect(url_for("messages"))


# -------------------------------------------------------
# Exercise 2: Success Message
# -------------------------------------------------------

@app.route("/exercise2")
def exercise2():

    flash(
        "Registration successful!",
        "success"
    )

    return redirect(url_for("messages"))


# -------------------------------------------------------
# Exercise 3: Error Message
# -------------------------------------------------------

@app.route("/exercise3")
def exercise3():

    flash(
        "Invalid username or password.",
        "error"
    )

    return redirect(url_for("messages"))


# -------------------------------------------------------
# Exercise 4: Warning Message
# -------------------------------------------------------

@app.route("/exercise4")
def exercise4():

    flash(
        "Please complete your profile.",
        "warning"
    )

    return redirect(url_for("messages"))


# -------------------------------------------------------
# Exercise 5: Multiple Messages
# -------------------------------------------------------

@app.route("/exercise5")
def exercise5():

    flash("Login successful!", "success")
    flash("Profile incomplete.", "warning")
    flash("Welcome back!", "info")

    return redirect(url_for("messages"))


# -------------------------------------------------------
# Exercise 6: Retrieve Categories
# -------------------------------------------------------

@app.route("/exercise6")
def exercise6():

    flash("Success message", "success")
    flash("Error message", "error")

    messages = get_flashed_messages(
        with_categories=True
    )

    return {
        "messages": messages
    }


# -------------------------------------------------------
# Exercise 7: Category Filtering
# -------------------------------------------------------

@app.route("/exercise7")
def exercise7():

    flash("Saved successfully", "success")
    flash("Please review the data", "warning")

    messages = get_flashed_messages(
        with_categories=True,
        category_filter=["success"]
    )

    return {
        "success_messages": messages
    }


# -------------------------------------------------------
# Display Messages
# -------------------------------------------------------

@app.route("/messages")
def messages():

    return render_template_string("""
        <h1>Flash Message Results</h1>

        {% with messages = get_flashed_messages(
            with_categories=true
        ) %}

            {% for category, message in messages %}

                <p>
                    <strong>{{ category }}:</strong>
                    {{ message }}
                </p>

            {% else %}

                <p>No pending messages.</p>

            {% endfor %}

        {% endwith %}
    """)


if __name__ == "__main__":

    print("Running Module 15 Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
