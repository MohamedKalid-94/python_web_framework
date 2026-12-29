"""Module 09: serving CSS, JavaScript and images."""

from flask import Flask, render_template

# Flask serves the "static" folder automatically at /static/.
app = Flask(__name__)

@app.route("/")
def home():
    """Show a page that uses static files."""
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)