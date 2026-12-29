"""Module 25: logging requests and errors."""

from time import perf_counter

from flask import Flask, g, request

from log_config import setup_logging

# Configure logging before creating the app.
setup_logging()
app = Flask(__name__)


@app.before_request
def start_timer():
    """Remember when the request started."""
    g.start = perf_counter()


@app.after_request
def log_request(response):
    """Record one line for each request."""
    elapsed = (perf_counter() - g.start) * 1000
    app.logger.info(
        "%s %s -> %s (%.1f ms)",
        request.method, request.path, response.status_code, elapsed,
    )
    return response


@app.get("/")
def home():
    """Home page."""
    app.logger.debug("Home page requested")
    return "Logging demo"


@app.get("/divide/<int:a>/<int:b>")
def divide(a, b):
    """Divide two numbers."""
    if b == 0:
        app.logger.warning("Division by zero attempted, a=%s", a)
        return {"error": "cannot divide by zero"}, 400
    return {"result": a / b}


@app.get("/crash")
def crash():
    """Cause an error. Flask logs the traceback itself."""
    raise RuntimeError("Demo failure")


if __name__ == "__main__":
    # Debug off: the reloader can disturb log file rotation.
    app.run(debug=False)