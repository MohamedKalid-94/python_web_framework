"""Module 10: reading data with the request object."""

from flask import Flask, request

app = Flask(__name__)

@app.get("/info")
def info():
    """Show basic details about the request."""
    return {
        "method": request.method,
        "path": request.path,
        "client_ip": request.remote_addr,
        "browser": request.headers.get("User-Agent", "unknown"),
    }

@app.get("/search")
def search():
    """Read values from the query string."""
    query = request.args.get("q", "")
    page = request.args.get("page", default=1, type=int)
    tags = request.args.getlist("tag")

    return {"query": query, "page": page, "tags": tags}

@app.post("/form")
def read_form():
    """Read form data."""
    return {"name": request.form.get("name", "guest")}

@app.post("/json")
def read_json():
    """Read a JSON body."""
    data = request.get_json(silent=True)

    if data is None:
        return {"error": "send valid JSON"}, 400
    return {"received": data}

if __name__ == "__main__":
    app.run(debug=True)