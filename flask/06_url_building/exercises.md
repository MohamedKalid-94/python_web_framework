
"""
=========================================================
Module 06: Flask URL Building
Topic: Practical Exercises
=========================================================
"""

from flask import Flask, url_for, redirect

app = Flask(__name__)


# Exercise 1:
# Create a home route.
# Generate its URL using url_for("home").


# Exercise 2:
# Create an /employee/<int:employee_id> route.
# Generate its URL for employee ID 101.


# Exercise 3:
# Create a /course/<string:course_name> route.
# Generate its URL for Python.


# Exercise 4:
# Create a /product/<int:product_id>/<string:name> route.
# Generate a URL for product ID 10 and name Laptop.


# Exercise 5:
# Create a /search route.
# Generate a URL with:
# q=flask
# page=3


# Exercise 6:
# Create a route with custom endpoint:
# dashboard_page
#
# Generate its URL using url_for().


# Exercise 7:
# Create an /old-dashboard route.
# Redirect it to the dashboard endpoint using:
# redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
