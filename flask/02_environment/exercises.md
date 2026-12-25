
"""
=========================================================
Module 02: Flask Environment Setup
File: exercises.py
=========================================================

Complete these exercises independently.

Difficulty:
Beginner -> Intermediate -> Advanced
"""

import os
import sys
import platform
from importlib.metadata import version, PackageNotFoundError


# =========================================================
# BEGINNER EXERCISES
# =========================================================

# Exercise 1:
# Display the following:
# - Python version
# - Python executable path
# - Operating system


# Exercise 2:
# Display the pip version using subprocess.


# Exercise 3:
# Check whether Flask is installed.
#
# If installed:
# Print its version.
#
# Otherwise:
# Print "Flask is not installed."


# Exercise 4:
# Read the following environment variables:
# - APP_NAME
# - APP_ENV
#
# If they are missing, display default values.


# =========================================================
# INTERMEDIATE EXERCISES
# =========================================================

# Exercise 5:
# Write a function to identify whether a virtual
# environment is currently active.
#
# Hint:
# Compare sys.prefix and sys.base_prefix.


# Exercise 6:
# Create a function that checks whether these
# packages are installed:
#
# - Flask
# - Jinja2
# - Werkzeug
#
# Display their versions.


# Exercise 7:
# Create a function to display all Python paths
# available in sys.path.


# Exercise 8:
# Write a function that checks whether the current
# Python version is 3.11 or above.
#
# Display an appropriate message.


# =========================================================
# ADVANCED EXERCISES
# =========================================================

# Exercise 9:
# Build an environment diagnostic tool.
#
# Display:
# - Python version
# - Python executable
# - pip version
# - Virtual environment status
# - Flask installation status
# - Flask version


# Exercise 10:
# Build a dependency verification tool.
#
# Requirements:
# 1. Maintain a list of required packages.
# 2. Check each package.
# 3. Display installed package versions.
# 4. Identify missing packages.


# Exercise 11:
# Build a configuration reader using os.getenv().
#
# Read:
# - APP_NAME
# - APP_ENV
# - DATABASE_URL
#
# Provide default values where appropriate.


# =========================================================
# BONUS CHALLENGE
# =========================================================

# Build a Flask Environment Health Checker.
#
# Requirements:
# 1. Verify Python version.
# 2. Verify pip availability.
# 3. Check virtual environment activation.
# 4. Check Flask installation.
# 5. Check required dependencies.
# 6. Display PASS or FAIL for each check.
# 7. Display a final environment readiness report.
