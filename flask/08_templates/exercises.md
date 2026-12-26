
"""
=========================================================
Module 08: Flask Templates
Topic: Practical Exercises
=========================================================
"""

from flask import Flask, render_template

app = Flask(__name__)


# Exercise 1:
# Create a route /student
# Pass student_name and course to student.html.


# Exercise 2:
# Create a route /employees
# Pass a list of employees to employees.html.
# Display employees using a Jinja2 for loop.


# Exercise 3:
# Create a route /result
# Pass marks to result.html.
# Use an if condition:
# Marks >= 50: Pass
# Otherwise: Fail


# Exercise 4:
# Create a route /skills
# Pass a list of skills to skills.html.
# Display skills in uppercase using a Jinja2 filter.


# Exercise 5:
# Create a base.html template.
# Create home.html that extends base.html.


# Exercise 6:
# Create a route /dashboard.
# Pass a dictionary with total_users and active_users.
# Display both values in dashboard.html.


# Exercise 7:
# Create a route /products.
# Pass a list of products containing:
# id, name and price.
# Display them in an HTML table.


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
