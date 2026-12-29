"""Module 17: use a ready-made extension and one of your own."""

from flask import Flask
from flask_cors import CORS

from request_timer import RequestTimer

app = Flask(__name__)

# Ready-made extension: let one frontend origin call the /api/ routes.
CORS(app, resources={r"/api/*": {"origins": "http://localhost:3000"}})

# Our own extension, created first and connected afterwards.
timer = RequestTimer()
timer.init_app(app)


@app.get("/api/hello")
def hello():
    """Return a greeting."""
    return {"message": "Hello from an extended Flask app"}


if __name__ == "__main__":
    app.run(debug=True)