
"""
=========================================================
Module 05: Flask Variable Rules
Topic: Practical Exercises
=========================================================
"""

from flask import Flask

app = Flask(__name__)


# Exercise 1:
# Create a route:
# /employee/<string:employee_name>
#
# Return a welcome message using employee_name.


# Exercise 2:
# Create a route:
# /department/<int:department_id>
#
# Return department_id and its data type.


# Exercise 3:
# Create a route:
# /salary/<float:salary_amount>
#
# Return the salary amount.


# Exercise 4:
# Create a route:
# /documents/<path:document_path>
#
# Return the complete document path.


# Exercise 5:
# Create a route:
# /course/<int:course_id>/<string:course_name>
#
# Return both values.


# Exercise 6:
# Create an any converter route that accepts:
# python, java, and javascript.
#
# Example:
# /language/python


# Exercise 7:
# Create a route:
# /order/<uuid:order_id>
#
# Return the order ID as a string.


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
