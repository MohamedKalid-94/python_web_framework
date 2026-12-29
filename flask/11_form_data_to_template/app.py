"""Module 11: send form data to a template."""

from flask import Flask, render_template, request

app = Flask(__name__)


@app.get("/")
def show_form():
    """Show the empty form."""
    return render_template("form.html")


@app.post("/result")
def show_result():
    """Read the form and display the values."""
    name = request.form.get("name", "").strip()
    course = request.form.get("course", "")
    # Checkboxes can send several values under one name.
    skills = request.form.getlist("skills")

    if not name:
        error = "Name is required."
        return render_template("form.html", error=error), 400

    return render_template(
        "result.html", name=name, course=course, skills=skills
    )

if __name__ == "__main__":
    app.run(debug=True)