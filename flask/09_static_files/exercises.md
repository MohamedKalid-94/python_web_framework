
"""
=========================================================
Module 09: Flask Static Files
Topic: Practical Exercises
=========================================================
"""

from flask import Flask, render_template, url_for

app = Flask(__name__)


# Exercise 1:
# Create a route /services.
# Render services.html.


# Exercise 2:
# Create a CSS file:
# static/css/custom.css
#
# Connect it to services.html using url_for().


# Exercise 3:
# Create a JavaScript file:
# static/js/custom.js
#
# Display a message when a button is clicked.


# Exercise 4:
# Store an image inside:
# static/images/
#
# Display the image inside services.html.


# Exercise 5:
# Create a route /asset-info.
# Generate URLs for:
# custom.css
# custom.js
# Your image.


# Exercise 6:
# Create a custom static folder named assets.
# Configure Flask to use it.


# Exercise 7:
# Inspect the browser Network tab.
# Find the CSS and JavaScript requests and verify
# that they return HTTP 200.


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
