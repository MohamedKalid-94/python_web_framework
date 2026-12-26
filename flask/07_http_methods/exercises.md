
"""
=========================================================
Module 07: Flask HTTP Methods
Topic: Practical Exercises
=========================================================
"""

from flask import Flask, request

app = Flask(__name__)


# Exercise 1:
# Create a GET route /products
# Return a list of three products.


# Exercise 2:
# Create a POST route /products
# Accept product name and price from JSON.
# Return a 201 status code.


# Exercise 3:
# Create a PUT route /products/<int:product_id>
# Accept product name and price.
# Replace the existing product data.


# Exercise 4:
# Create a PATCH route /products/<int:product_id>
# Update only the supplied product fields.


# Exercise 5:
# Create a DELETE route /products/<int:product_id>
# Delete a product from your temporary dictionary.


# Exercise 6:
# Create a route /method-check
# Allow GET and POST.
# Return request.method.


# Exercise 7:
# Return 404 when a requested product does not exist.


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
