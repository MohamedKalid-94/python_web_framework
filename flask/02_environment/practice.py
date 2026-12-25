
"""
=========================================================
Module 02: Flask Environment Setup
File: practice.py
=========================================================

Purpose: 
Understand Python environment and dependency management.

Run:
python practice.py

Note:
Run this file using your activated virtual environment.
"""

import os
import sys
import platform
import subprocess
from importlib.metadata import version, PackageNotFoundError

# =========================================================
# 1. Python Version Information
# =========================================================

def python_version_demo():
    print("\n1. PYTHON VERSION INFORMATION")
    print("Python Version:", sys.version)
    print("Python Version Info:", sys.version_info)
    print("Python Executable:", sys.executable)
    print("Operating System:", platform.system())
    print("Platform:", platform.platform())

# =========================================================
# 2. Python Environment Information
# =========================================================

def environment_demo():
    print("\n2. ENVIRONMENT INFORMATION")
    print("Virtual Environment:", sys.prefix)
    print("Base Python:", sys.base_prefix)

    if sys.prefix != sys.base_prefix:
        print("Virtual Environment: Active")
    else:
        print("Virtual Environment: Not Active")

# =========================================================
# 3. pip Information
# =========================================================

def pip_demo():
    print("\n3. PIP INFORMATION")

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout.strip())
    except subprocess.CalledProcessError as error:
        print("Unable to retrieve pip information.")
        print(error.stderr)

# =========================================================
# 4. Installed Package Verification
# =========================================================

def package_demo():
    print("\n4. PACKAGE INFORMATION")

    packages = ["flask", "pip", "werkzeug", "jinja2"]
    for package in packages:
        try:
            package_version = version(package)
            print(f"{package}: {package_version}")
        except PackageNotFoundError:
            print(f"{package}: Not Installed")

# =========================================================
# 5. Environment Variables
# =========================================================

def environment_variable_demo():
    print("\n5. ENVIRONMENT VARIABLES")
    app_name = os.getenv("APP_NAME", "Flask Practice")
    environment = os.getenv("APP_ENV","development")

    print("Application Name:", app_name)
    print("Application Environment:", environment)

# =========================================================
# 6. Python Path Information
# =========================================================

def python_path_demo():
    print("\n6. PYTHON PATH")
    for path in sys.path:
        print(path)

# =========================================================
# 7. Dependency Verification
# =========================================================

def dependency_verification_demo():
    print("\n7. DEPENDENCY VERIFICATION")
    required_packages = ["flask","jinja2","werkzeug"]

    for package in required_packages:
        try:
            version(package)
            print(f"{package}: Available")
        except PackageNotFoundError:
            print(f"{package}: Missing")

# =========================================================
# MAIN FUNCTION
# =========================================================

def main():
    print("=" * 60)
    print("MODULE 02 - FLASK ENVIRONMENT SETUP")
    print("=" * 60)

    python_version_demo()
    environment_demo()
    pip_demo()
    package_demo()
    environment_variable_demo()
    python_path_demo()
    dependency_verification_demo()

if __name__ == "__main__":
    main()