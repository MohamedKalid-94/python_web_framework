
"""
=========================================================
Module 10: Flask Request Object
Topic: Practical Exercises
=========================================================
"""

from flask import Flask, request

app = Flask(__name__)


# Exercise 1: Display HTTP method
@app.route("/exercise1", methods=["GET", "POST"])
def exercise1():

    return {
        "method": request.method
    }


# Exercise 2: Search for a job
@app.route("/exercise2")
def exercise2():

    keyword = request.args.get("keyword")
    location = request.args.get("location")

    return {
        "keyword": keyword,
        "location": location
    }


# Exercise 3: Receive registration form data
@app.route("/exercise3", methods=["POST"])
def exercise3():

    name = request.form.get("name")
    email = request.form.get("email")

    return {
        "name": name,
        "email": email,
        "message": "Registration data received"
    }


# Exercise 4: Receive JSON data
@app.route("/exercise4", methods=["POST"])
def exercise4():

    data = request.get_json(silent=True) or {}

    return {
        "received_data": data
    }


# Exercise 5: Display selected headers
@app.route("/exercise5")
def exercise5():

    return {
        "user_agent": request.headers.get("User-Agent"),
        "accept": request.headers.get("Accept")
    }


# Exercise 6: Display URL information
@app.route("/exercise6")
def exercise6():

    return {
        "path": request.path,
        "url": request.url
    }


# Exercise 7: Check JSON content type
@app.route("/exercise7", methods=["POST"])
def exercise7():

    return {
        "is_json": request.is_json
    }


if __name__ == "__main__":

    print("Running Flask Request Object Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
