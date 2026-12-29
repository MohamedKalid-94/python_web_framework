"""Module 08: HTML pages with Jinja2 templates."""

from flask import Flask, render_template

app = Flask(__name__)

STUDENTS = {
    "asha": {"Maths": 88, "Science": 92, "English": 75},
    "ravi": {"Maths": 35, "Science": 61, "English": 48},
}

@app.route("/")
def home():
    """List all students."""
    return render_template("index.html", names=STUDENTS.keys())

@app.route("/student/<name>")
def student(name):
    """Show one student's marks."""
    marks = STUDENTS.get(name, {})
    # Avoid dividing by zero when the student is unknown.
    average = sum(marks.values()) / len(marks) if marks else 0

    return render_template(
        "student.html", name=name, marks=marks, average=average
    )

if __name__ == "__main__":
    app.run(debug=True)