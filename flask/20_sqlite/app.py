"""Module 20: Flask with SQLite."""

from flask import Flask, redirect, render_template, request, url_for

from db import close_db, get_db, init_db, load_sql

app = Flask(__name__)
app.teardown_appcontext(close_db)


@app.get("/")
def home():
    """List all students."""
    students = get_db().execute(load_sql("select_students.sql")).fetchall()
    return render_template("index.html", students=students)


@app.post("/add")
def add_student():
    """Insert a student."""
    name = request.form.get("name", "").strip()
    course = request.form.get("course", "").strip()

    if name and course:
        db = get_db()
        with db:  # commits on success, rolls back on error
            db.execute(load_sql("insert_student.sql"), (name, course))

    return redirect(url_for("home"))


@app.post("/delete/<int:student_id>")
def delete_student(student_id):
    """Delete a student."""
    db = get_db()
    with db:
        db.execute(load_sql("delete_student.sql"), (student_id,))

    return redirect(url_for("home"))


if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True)
    