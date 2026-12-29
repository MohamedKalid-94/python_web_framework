"""Module 02: check that the Flask environment is set up correctly."""

import sys
from importlib.metadata import PackageNotFoundError, version

def in_virtual_environment():
    """Return True if Python is running inside a virtual environment."""
    return sys.prefix != sys.base_prefix

def get_package_version(name):
    """Return the installed version of a package, or a message."""
    try:
        return version(name)
    except PackageNotFoundError:
        return "not installed"

def main():
    """Print the details of the current environment."""
    print(f"Python version : {sys.version.split()[0]}")
    print(f"Python path    : {sys.executable}")
    print(f"Virtual env    : {in_virtual_environment()}")

    for package in ("flask", "werkzeug", "jinja2"):
        print(f"{package:<15}: {get_package_version(package)}")

if __name__ == "__main__":
    main()