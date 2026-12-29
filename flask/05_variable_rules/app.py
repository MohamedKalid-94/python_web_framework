"""Module 05: variable rules - reading values from the URL."""

from flask import Flask

app = Flask(__name__)

# Default converter is string (no slashes allowed).
@app.route("/user/<username>")
def show_user(username):
    """Greet a user by name."""
    return f"Hello, {username}!"

# int: only positive whole numbers.
@app.route("/post/<int:post_id>")
def show_post(post_id):
    """Show a post number."""
    return f"Post number {post_id}"

# float: needs a decimal point.
@app.route("/price/<float:amount>")
def show_price(amount):
    """Show a price with two decimals."""
    return f"Price: {amount:.2f}"

# path: like string, but slashes are allowed.
@app.route("/files/<path:file_path>")
def show_file(file_path):
    """Show the requested file path."""
    return f"File: {file_path}"

# uuid: a unique ID in the standard format.
@app.route("/order/<uuid:order_id>")
def show_order(order_id):
    """Show an order ID."""
    return f"Order: {order_id}"

if __name__ == "__main__":
    app.run(debug=True)