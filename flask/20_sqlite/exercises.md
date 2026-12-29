"""
=========================================================
Module 20: Flask SQLite Database
File: exercises.py
Purpose: SQLite CRUD Exercises
=========================================================
"""
import os
import sqlite3

from flask import Flask, jsonify, request
app = Flask(__name__)

DATABASE_PATH = os.path.join(app.instance_path,"exercise.db")
os.makedirs(app.instance_path, exist_ok=True)

# -------------------------------------------------------
# Database Connection
# -------------------------------------------------------
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection

# -------------------------------------------------------
# Initialize Database
# -------------------------------------------------------
def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL
            )
            """
        )
initialize_database()

# -------------------------------------------------------
# Home
# -------------------------------------------------------
@app.route("/")
def home():
    return {
        "message": "Module 20 SQLite Exercises",
        "available_routes": [
            "/students",
            "/add-student",
            "/student/1",
            "/update-student/1",
            "/delete-student/1",
            "/search-students?q=Python"
        ]
    }

# -------------------------------------------------------
# Exercise 1: Insert Student
# -------------------------------------------------------
@app.route("/add-student", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    course = data.get("course", "").strip()

    if not all([name, email, course]):
        return jsonify({
            "error": "Name, email and course are required."
        }), 400
    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """
                INSERT INTO students (name, email, course)
                VALUES (?, ?, ?)
                """,
                (name, email, course)
            )
            student_id = cursor.lastrowid
        return jsonify({
            "message": "Student added successfully.",
            "student_id": student_id
        }), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Student email already exists."}), 409

# -------------------------------------------------------
# Exercise 2: Retrieve Students
# -------------------------------------------------------
@app.route("/students")
def students():
    with get_connection() as connection:
        records = connection.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return jsonify({
        "students": [dict(record) for record in records]
    })

# -------------------------------------------------------
# Exercise 3: Retrieve One Student
# -------------------------------------------------------
@app.route("/student/<int:student_id>")
def student_detail(student_id):
    with get_connection() as connection:
        record = connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()
    if record is None:
        return jsonify({
            "error": "Student not found."
        }), 404
    return jsonify(dict(record))


# -------------------------------------------------------
# Exercise 4: Update Student
# -------------------------------------------------------
@app.route("/update-student/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    course = data.get("course", "").strip()
    if not all([name, email, course]):
        return jsonify({"error": "All fields are required."}), 400
    try:
        with get_connection() as connection:
            cursor = connection.execute(
                """
                UPDATE students
                SET name = ?, email = ?, course = ?
                WHERE id = ?
                """,
                (name, email, course, student_id)
            )
            if cursor.rowcount == 0:
                return jsonify({
                    "error": "Student not found."
                }), 404
        return jsonify({
            "message": "Student updated successfully."
        })
    except sqlite3.IntegrityError:
        return jsonify({
            "error": "Student email already exists."
        }), 409

# -------------------------------------------------------
# Exercise 5: Delete Student
# -------------------------------------------------------
@app.route("/delete-student/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM students WHERE id = ?",(student_id,))
        if cursor.rowcount == 0:
            return jsonify({"error": "Student not found."}), 404
    return jsonify({"message": "Student deleted successfully."})

# -------------------------------------------------------
# Exercise 6: Search Students
# -------------------------------------------------------
@app.route("/search-students")
def search_students():
    search_term = request.args.get("q", "").strip()
    with get_connection() as connection:
        records = connection.execute(
            """
            SELECT * FROM students
            WHERE name LIKE ?
               OR email LIKE ?
               OR course LIKE ?
            """,
            (
                f"%{search_term}%",
                f"%{search_term}%",
                f"%{search_term}%"
            )
        ).fetchall()
    return jsonify({
        "students": [dict(record) for record in records]
    })

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("Module 20 - SQLite Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(host="127.0.0.1",port=5002,debug=True)