"""Module 21: CRUD with Flask-SQLAlchemy."""

from flask import Flask, redirect, render_template, request, url_for

from models import Student, db

app = Flask(__name__)
# A relative SQLite path is created inside the "instance" folder.
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
db.init_app(app)


@app.get("/")
def home():
    """Read all students."""
    query = db.select(Student).order_by(Student.id)
    students = db.session.execute(query).scalars().all()
    return render_template("index.html", students=students)


@app.post("/add")
def add_student():
    """Create a student."""
    name = request.form.get("name", "").strip()
    course = request.form.get("course", "").strip()

    if name and course:
        db.session.add(Student(name=name, course=course))
        db.session.commit()

    return redirect(url_for("home"))


@app.post("/toggle/<int:student_id>")
def toggle_student(student_id):
    """Update the completed status."""
    student = db.get_or_404(Student, student_id)
    student.completed = not student.completed
    db.session.commit()
    return redirect(url_for("home"))


@app.post("/delete/<int:student_id>")
def delete_student(student_id):
    """Delete a student."""
    student = db.get_or_404(Student, student_id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for("home"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # creates missing tables only
    app.run(debug=True)