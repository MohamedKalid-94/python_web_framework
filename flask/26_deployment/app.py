"""Module 26: an app ready for a production server."""

import os
from flask import Flask
app = Flask(__name__)


@app.get("/")
def home():
    """Home page."""
    return {"message": "Flask is deployed"}

@app.get("/health")
def health():
    """Let the hosting platform check that the app is alive."""
    return {"status": "ok"}

if __name__ == "__main__":
    # Local development only. Production uses Gunicorn or Waitress.
    app.run(port=int(os.getenv("PORT", "5000")))