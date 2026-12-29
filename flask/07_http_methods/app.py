"""Module 07: HTTP methods - GET, POST and DELETE."""

from flask import Flask, abort, redirect, request, url_for
from markupsafe import escape

app = Flask(__name__)

# Data kept in memory. It resets when the server restarts.
items = {1: "Notebook"}

LOGIN_FORM = """
<form method="post">
    <input name="username" placeholder="Your name" required>
    <button type="submit">Login</button>
</form>
"""

# One URL handles both showing and submitting the form.
# This shows how methods work. It is not real authentication.
@app.route("/login", methods=["GET", "POST"])
def login():
    """GET shows the form. POST reads it."""
    if request.method == "POST":
        username = request.form["username"]
        # Redirect after POST so a refresh does not resubmit.
        return redirect(url_for("welcome", username=username))
    return LOGIN_FORM

@app.get("/welcome/<username>")
def welcome(username):
    """Greet the user."""
    return f"Welcome, {escape(username)}!"

@app.get("/items")
def list_items():
    """Return all items."""
    return items

@app.post("/items")
def add_item():
    """Add an item from a JSON body."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data.get("name"):
        return {"error": "name is required"}, 400

    item_id = max(items, default=0) + 1
    items[item_id] = data["name"]
    return {"id": item_id, "name": data["name"]}, 201

@app.delete("/items/<int:item_id>")
def delete_item(item_id):
    """Delete one item."""
    if item_id not in items:
        abort(404)

    del items[item_id]
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)