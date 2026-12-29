"""Module 22: a configured Flask app."""

from flask import Flask

from config import get_config

app = Flask(__name__)
app.config.from_object(get_config())


@app.get("/")
def home():
    """Show safe settings only. Never return secrets."""
    return {
        "app_name": app.config["APP_NAME"],
        "debug": app.config["DEBUG"],
    }


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])