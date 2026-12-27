
"""
=========================================================
Module 14: Flask Redirects and Error Handling
Practical Exercises
=========================================================
"""

from flask import (
    Flask,
    request,
    redirect,
    url_for,
    abort
)

app = Flask(__name__)


# -------------------------------------------------------
# Exercise 1: Basic Redirect
# -------------------------------------------------------

@app.route("/exercise1")
def exercise1():

    return redirect(url_for("home"))


@app.route("/")
def home():

    return "Welcome to Flask Redirect Exercises"


# -------------------------------------------------------
# Exercise 2: Redirect to Profile
# -------------------------------------------------------

@app.route("/profile")
def profile():

    return {
        "message": "Welcome to your profile"
    }


@app.route("/exercise2")
def exercise2():

    return redirect(url_for("profile"))


# -------------------------------------------------------
# Exercise 3: Redirect with Status Code
# -------------------------------------------------------

@app.route("/exercise3")
def exercise3():

    return redirect(
        url_for("home"),
        code=302
    )


# -------------------------------------------------------
# Exercise 4: Return 404 Error
# -------------------------------------------------------

@app.route("/exercise4")
def exercise4():

    abort(404)


# -------------------------------------------------------
# Exercise 5: Return 403 Error
# -------------------------------------------------------

@app.route("/exercise5")
def exercise5():

    abort(403)


# -------------------------------------------------------
# Exercise 6: Handle Division by Zero
# -------------------------------------------------------

@app.route("/exercise6/<int:a>/<int:b>")
def exercise6(a, b):

    try:

        result = a / b

        return {
            "result": result
        }

    except ZeroDivisionError:

        return {
            "error": "Cannot divide by zero"
        }, 400


# -------------------------------------------------------
# Exercise 7: Custom 404 Handler
# -------------------------------------------------------

@app.errorhandler(404)
def not_found(error):

    return {
        "error": "Page not found",
        "status": 404
    }, 404


# -------------------------------------------------------
# Exercise 8: Custom 403 Handler
# -------------------------------------------------------

@app.errorhandler(403)
def forbidden(error):

    return {
        "error": "You are not allowed to access this resource",
        "status": 403
    }, 403


if __name__ == "__main__":

    print("Running Module 14 Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
