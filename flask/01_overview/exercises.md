
"""
=========================================================
Module 01: Flask Overview
File: exercises.py
=========================================================

Complete these exercises independently.

Difficulty:
Beginner -> Intermediate -> Advanced
"""

# =========================================================
# BEGINNER EXERCISES
# =========================================================

# Exercise 1:
# Create a dictionary containing:
# - Framework name
# - Programming language
# - Framework type
#
# Print all the details.


# Exercise 2:
# Create a list containing five HTTP methods.
# Display each method using a loop.


# Exercise 3:
# Create two functions:
# home()
# about()
#
# Each function should return a different message.


# =========================================================
# INTERMEDIATE EXERCISES
# =========================================================

# Exercise 4:
# Create a dictionary containing URL paths
# and their corresponding view functions.
#
# Example:
# "/"       -> home()
# "/about"  -> about()
# "/contact" -> contact()
#
# Accept a requested path and execute its function.


# Exercise 5:
# Create a request dictionary containing:
# - method
# - path
# - username
#
# Create a response dictionary containing:
# - status_code
# - message
#
# Display both dictionaries.


# Exercise 6:
# Simulate HTTP status handling.
#
# If a requested URL exists, return 200.
# Otherwise, return 404.


# =========================================================
# ADVANCED EXERCISES
# =========================================================

# Exercise 7:
# Create a simple request-response simulation.
#
# Input:
# HTTP method and URL path.
#
# Process:
# Identify the URL.
# Execute the matching function.
#
# Output:
# Appropriate response message.


# Exercise 8:
# Design a student API response using dictionaries.
#
# Include:
# - student_id
# - student_name
# - course
# - status_code


# Exercise 9:
# Explain using comments:
# How does a browser request reach a Python web application?
#
# Describe:
# Client -> Server -> Routing -> View Function -> Response


# Exercise 10:
# Compare Flask, Django and FastAPI using a dictionary.
#
# Include:
# - Framework type
# - Main purpose
# - Important features


# =========================================================
# BONUS CHALLENGE
# =========================================================

# Build a console-based mini web framework simulation.
#
# Requirements:
# 1. Create at least three routes.
# 2. Support GET requests.
# 3. Return 404 for unknown routes.
# 4. Display request and response details.
# 5. Use separate functions for each route.