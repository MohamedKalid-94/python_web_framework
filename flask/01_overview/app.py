"""Module 01: Flask Overview - your first web application."""

from flask import Flask

# Create the application object.
# __name__ helps Flask find files that belong to this app.
app = Flask(__name__)

# A route connects a URL to a Python function.
@app.route("/")
def home():
    """Show the home page."""
    return "<h1>Hello, Flask!</h1>"

@app.route("/about")
def about():
    """Show a short description of Flask."""
    return "<p>Flask is a lightweight Python web framework.</p>"

@app.route("/tools")
def tools():
    """Return a dictionary. Flask turns it into JSON."""
    return {
        "framework": "Flask",
        "server_toolkit": "Werkzeug",
        "template_engine": "Jinja2",
    }

# Runs only when you start this file directly.
if __name__ == "__main__":
    # debug=True reloads on code changes. Never use it in production.
    app.run(debug=True)