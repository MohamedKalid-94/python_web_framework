
"""
=========================================================
Module 04: Flask Routing
Topic: Routing Exercises
=========================================================
"""

from flask import Flask

app = Flask(__name__)


# Exercise 1:
# Create a route /welcome
# Return "Welcome to Flask Learning"


# Exercise 2:
# Create a route /student
# Return student information as HTML.


# Exercise 3:
# Create a route /courses
# Return a JSON-compatible dictionary containing
# three course names.


# Exercise 4:
# Create a route /dashboard
# Return an HTML heading and paragraph.


# Exercise 5:
# Create a route /status
# Return:
# {
#     "status": "Active",
#     "module": "04"
# }


# Exercise 6:
# Create a route /organization
# Use a custom endpoint name:
# organization_page


# Exercise 7:
# Create a route /help
# Return a simple help message.


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
