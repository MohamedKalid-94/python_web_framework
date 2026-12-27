
"""
=========================================================
Module 12: Flask Cookies
Practical Exercises
=========================================================
"""

from flask import Flask, request, make_response

app = Flask(__name__)


# -------------------------------------------------------
# Exercise 1: Create a Cookie
# -------------------------------------------------------

@app.route("/exercise1")
def exercise1():

    response = make_response("Cookie created")

    response.set_cookie(
        "student",
        "Kalid"
    )

    return response


# -------------------------------------------------------
# Exercise 2: Read a Cookie
# -------------------------------------------------------

@app.route("/exercise2")
def exercise2():

    student = request.cookies.get("student")

    return {
        "student": student
    }


# -------------------------------------------------------
# Exercise 3: Update a Cookie
# -------------------------------------------------------

@app.route("/exercise3")
def exercise3():

    response = make_response("Cookie updated")

    response.set_cookie(
        "student",
        "Python Developer"
    )

    return response


# -------------------------------------------------------
# Exercise 4: Delete a Cookie
# -------------------------------------------------------

@app.route("/exercise4")
def exercise4():

    response = make_response("Cookie deleted")

    response.delete_cookie("student")

    return response


# -------------------------------------------------------
# Exercise 5: Store Preferred Job Location
# -------------------------------------------------------

@app.route("/exercise5")
def exercise5():

    response = make_response(
        "Preferred job location saved"
    )

    response.set_cookie(
        "preferred_location",
        "Chennai",
        max_age=86400
    )

    return response


# -------------------------------------------------------
# Exercise 6: Display All Cookies
# -------------------------------------------------------

@app.route("/exercise6")
def exercise6():

    return {
        "all_cookies": request.cookies.to_dict()
    }


if __name__ == "__main__":

    print("Running Module 12 Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
