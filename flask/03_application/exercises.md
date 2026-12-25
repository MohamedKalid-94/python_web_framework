
"""
=========================================================
Module 03: Flask Application
File: exercises.py
=========================================================

Difficulty:
Beginner -> Intermediate -> Advanced
=========================================================
"""

from flask import Flask


# =========================================================
# BEGINNER EXERCISES
# =========================================================

# Exercise 1:
# Import Flask and create an application instance.
#
# Expected:
# app = Flask(__name__)


# Exercise 2:
# Print the following:
# - Application instance
# - Application type
# - Current module name


# Exercise 3:
# Create a Flask application.
#
# Configure:
# DEBUG = True
# TESTING = False
#
# Print the configuration values.


# Exercise 4:
# Create a Flask application with one route.
#
# URL: /
# Function: home()
# Response: "Welcome to My Flask Application"


# =========================================================
# INTERMEDIATE EXERCISES
# =========================================================

# Exercise 5:
# Create an application with the following configuration:
#
# DEBUG = True
# TESTING = False
#
# SECRET_KEY = "development-key"
#
# Display the configuration values.


# Exercise 6:
# Create an application with the following endpoints:
#
# /          -> Home page
# /about     -> About page
# /contact   -> Contact page
#
# Return different HTML responses.


# Exercise 7:
# Create a Flask application that returns JSON.
#
# URL: /health
#
# Expected response:
# {
#     "application": "Flask Practice",
#     "status": "Running"
# }


# Exercise 8:
# Run your Flask application on:
#
# Host: 127.0.0.1
# Port: 8000
#
# Enable debug mode.


# =========================================================
# ADVANCED EXERCISES
# =========================================================

# Exercise 9:
# Create an application configuration function.
#
# Requirements:
# 1. Create Flask instance.
# 2. Configure DEBUG.
# 3. Configure TESTING.
# 4. Return the application instance.


# Exercise 10:
# Create a Flask application with the following:
#
# 1. Home endpoint.
# 2. About endpoint.
# 3. Health endpoint.
# 4. Custom host and port.
# 5. Debug mode.
#
# Print application configuration before starting.


# Exercise 11:
# Demonstrate the difference between:
#
# if __name__ == "__main__":
#
# and executing a Python file through import.
#
# Use two Python files if required.


# Exercise 12:
# Create a Flask application and explain through
# comments the application initialization process.
#
# Import -> Instance -> Configuration -> Routes -> Server


# =========================================================
# BONUS CHALLENGE
# =========================================================

# Build a Student Information Flask Application.
#
# Requirements:
#
# 1. Create a Flask application instance.
# 2. Configure the application.
# 3. Create a home endpoint.
# 4. Create an about endpoint.
# 5. Create a student endpoint returning JSON.
# 6. Create a health endpoint.
# 7. Run on port 8000.
# 8. Use the __main__ condition.
#
# Do not use a database.
# Focus on Flask application initialization.
