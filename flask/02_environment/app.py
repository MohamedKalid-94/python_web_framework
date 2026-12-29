"""Module 02: a Flask app configured through environment variables."""

import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    """Confirm that the environment works."""
    return "<h1>Environment is ready!</h1>"


if __name__ == "__main__":
    # Environment variables are always text, so convert them.
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "0") == "1"

    app.run(port=port, debug=debug)