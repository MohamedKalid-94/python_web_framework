
"""
=========================================================
Module 13: Flask Sessions
Practical Exercises
=========================================================
"""

import os

from flask import Flask, request, session

app = Flask(__name__)

app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-exercise-key-change-this"
)


# -------------------------------------------------------
# Exercise 1: Create a Session
# -------------------------------------------------------

@app.route("/exercise1")
def exercise1():

    session["username"] = "Kalid"

    return {
        "message": "Session created",
        "username": session["username"]
    }


# -------------------------------------------------------
# Exercise 2: Read a Session
# -------------------------------------------------------

@app.route("/exercise2")
def exercise2():

    return {
        "username": session.get("username", "Guest")
    }


# -------------------------------------------------------
# Exercise 3: Update a Session
# -------------------------------------------------------

@app.route("/exercise3")
def exercise3():

    session["username"] = "Python Developer"

    return {
        "message": "Session updated",
        "username": session["username"]
    }


# -------------------------------------------------------
# Exercise 4: Remove One Session Value
# -------------------------------------------------------

@app.route("/exercise4")
def exercise4():

    session.pop("username", None)

    return {
        "message": "Username removed",
        "remaining_session": dict(session)
    }


# -------------------------------------------------------
# Exercise 5: Create Multiple Session Values
# -------------------------------------------------------

@app.route("/exercise5")
def exercise5():

    session["username"] = "Kalid"
    session["role"] = "Developer"
    session["location"] = "Chennai"

    return {
        "message": "Multiple session values created",
        "session_data": dict(session)
    }


# -------------------------------------------------------
# Exercise 6: Clear All Session Values
# -------------------------------------------------------

@app.route("/exercise6")
def exercise6():

    session.clear()

    return {
        "message": "All session values cleared",
        "session_data": dict(session)
    }


# -------------------------------------------------------
# Exercise 7: Permanent Session
# -------------------------------------------------------

@app.route("/exercise7")
def exercise7():

    session["username"] = "Kalid"
    session.permanent = True

    return {
        "message": "Permanent session enabled",
        "permanent": session.permanent
    }


# -------------------------------------------------------
# Exercise 8: Form-Based Session
# -------------------------------------------------------

@app.route("/exercise8", methods=["GET", "POST"])
def exercise8():

    if request.method == "POST":

        username = request.form.get("username", "").strip()

        if not username:
            return "Username is required", 400

        session["username"] = username

        return {
            "message": "Username saved in session",
            "username": session["username"]
        }

    return """
        <h1>Session Form</h1>

        <form method="POST">
            <input
                type="text"
                name="username"
                placeholder="Enter username"
                required
            >
            <button type="submit">Save</button>
        </form>
    """


if __name__ == "__main__":

    print("Running Module 13 Session Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
