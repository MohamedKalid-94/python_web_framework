
# Module 02 - Environment Setup Notes

## 1. Python Environment Prerequisites

Before developing Flask applications, we need:

1. Python
2. pip
3. Code Editor
4. Terminal
5. Virtual Environment
6. Flask Package

Recommended:
Python 3.11 or later.

## 2. Python Version Verification

Check installed Python version.

Command:

python --version

Alternative:

python3 --version

Check Python executable location:

Windows:
where python

Linux / macOS:
which python3

## 3. Understanding pip

pip stands for Python package installer.

It is used to install and manage Python packages.

Examples:

Install Flask:
python -m pip install Flask

Check pip version:
python -m pip --version

List installed packages:
python -m pip list

Show package information:
python -m pip show Flask

Upgrade pip:
python -m pip install --upgrade pip

Best practice:
Use python -m pip to ensure pip belongs
to the Python interpreter being used.

## 4. Understanding Virtual Environments

A virtual environment is an isolated Python environment
for a particular project.

It helps manage project-specific dependencies.

Example:

Project A:
Flask 3.x

Project B:
Django 5.x

Both projects can maintain separate dependencies.

Benefits:

- Dependency isolation.
- Avoid package conflicts.
- Project-specific installations.
- Reproducible environments.
- Easier collaboration.

## 5. Creating a Virtual Environment

Command:

python -m venv venv

Explanation:

python:
Runs the Python interpreter.

-m:
Executes a Python module.

venv:
Python's built-in virtual environment module.

venv:
Name of the environment directory.

Alternative:

python -m venv .venv

Recommended:
Use .venv as a conventional environment directory name.

## 6. Activating Virtual Environment

Windows CMD:

venv\Scripts\activate

Windows PowerShell:

.\venv\Scripts\Activate.ps1

Linux / macOS:

source venv/bin/activate

After activation, the terminal usually displays
the environment name.

Example:

(venv) C:\projects\flask_practice>

## 7. Deactivating Virtual Environment

Command:

deactivate

This exits the currently activated virtual environment.

## 8. Installing Flask

First activate the virtual environment.

Then execute:

python -m pip install Flask

This installs Flask and its required dependencies
inside the active environment.

## 9. Verifying Flask Installation

Command:

python -m flask --version

Check installed package:

python -m pip show Flask

Check from Python:

import flask

print(flask.__version__)

Note:
The __version__ attribute is deprecated in modern Flask.
Use importlib.metadata.version("flask") instead.

## 10. requirements.txt

requirements.txt stores project dependencies
and their versions.

Generate dependency file:

python -m pip freeze > requirements.txt

Example:

Flask==3.x.x

The actual version depends on the installed release.

Install dependencies:

python -m pip install -r requirements.txt

Why is it important?

- Share dependencies with teammates.
- Recreate environments.
- Track package versions.
- Support deployment.

## 11. Environment Variables

Environment variables store configuration
outside application source code.

Examples:

FLASK_APP
FLASK_DEBUG
SECRET_KEY
DATABASE_URL

Read environment variables in Python:

import os

secret_key = os.getenv("SECRET_KEY")

Benefits:

- Separate configuration from code.
- Avoid hardcoding secrets.
- Support different environments.
- Improve configuration management.

Never commit real passwords or secret keys
to public repositories.

## 12. Dependency Management

Dependencies are external packages required
by an application.

Example:

Flask
Flask-SQLAlchemy
Flask-Migrate
Flask-WTF

Install a package:

python -m pip install Flask-SQLAlchemy

Remove a package:

python -m pip uninstall Flask-SQLAlchemy

List packages:

python -m pip list

## 13. Common Installation Errors

### Error 1: Python not recognized

Possible reason:
Python is not installed or not added to PATH.

Solution:
Install Python and configure PATH.

### Error 2: No module named flask

Possible reason:
Flask is not installed in the active environment.

Solution:

python -m pip install Flask

### Error 3: Virtual environment activation denied

Possible reason:
PowerShell execution policy prevents activation.

Solution:
Use Command Prompt or configure an appropriate
PowerShell execution policy.

### Error 4: Wrong Python interpreter

Possible reason:
VS Code is using a different interpreter.

Solution:
Select the interpreter from the project's
virtual environment.

### Error 5: pip command not found

Solution:

python -m ensurepip --upgrade

Then:

python -m pip install --upgrade pip

## 14. Best Practices

1. Create a virtual environment for every project.
2. Activate it before installing packages.
3. Use python -m pip.
4. Maintain requirements.txt.
5. Never commit the virtual environment folder.
6. Keep secrets outside source code.
7. Use the correct Python interpreter.
8. Keep dependencies organized.

## Summary

Environment setup is the foundation of Flask development.

A properly configured environment helps developers
install, manage and maintain project dependencies.
