"""Module 03: the Flask application object and how to run it."""

from flask import Flask, current_app

app = Flask(__name__)

# app.config stores settings, much like a dictionary.
app.config["APP_NAME"] = "My Flask App"

@app.route("/")
def home():
    """Show the application name from the settings."""
    # current_app points to the app that is handling this request.
    return f"<h1>Welcome to {current_app.config['APP_NAME']}</h1>"

def status():
    """Report that the application is running."""
    return {"status": "running"}

# Another way to register a route, without a decorator.
app.add_url_rule("/status", view_func=status)

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",  # only this computer can connect
        port=5000,
        debug=True,  # development only
    )