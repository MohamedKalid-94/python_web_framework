"""Module 24: a small app to test."""

from flask import Flask, abort, request

app = Flask(__name__)
items = {}


@app.get("/")
def home():
    """Home page."""
    return "Testing with Flask"


@app.get("/items")
def list_items():
    """Return all items."""
    return {"items": list(items.values())}


@app.post("/items")
def add_item():
    """Add one item."""
    data = request.get_json(silent=True)
    name = data.get("name") if isinstance(data, dict) else None

    if not isinstance(name, str) or not name.strip():
        return {"error": "name is required"}, 400

    item_id = len(items) + 1
    items[item_id] = {"id": item_id, "name": name.strip()}
    return items[item_id], 201


@app.get("/items/<int:item_id>")
def get_item(item_id):
    """Return one item."""
    if item_id not in items:
        abort(404)
    return items[item_id]