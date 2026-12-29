"""Module 04: routing - connecting URLs to functions."""

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    """Home page."""
    return "<h1>Home</h1>"

# Two URLs can share one function.
@app.route("/help")
@app.route("/support")
def help_page():
    """Show the help page."""
    return "<p>Help and support</p>"

# With a trailing slash: /projects redirects to /projects/
@app.route("/projects/")
def projects():
    """List projects."""
    return "<p>My projects</p>"

# Without a trailing slash: /about/ gives 404
@app.route("/about")
def about():
    """About page."""
    return "<p>About me</p>"

if __name__ == "__main__":
    # Print every registered URL and the function it calls.
    for rule in app.url_map.iter_rules():
        print(f"{rule.rule:<28} -> {rule.endpoint}")
    app.run(debug=True)