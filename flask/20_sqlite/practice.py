"""
=========================================================
Module 20: Flask SQLite Database
Project: ITJobRadar Candidate Management System
File: practice.py
=========================================================
"""

import os
import sqlite3

from flask import Flask, render_template,request,redirect,url_for,flash,abort
from database import get_db, init_app as init_database

# -------------------------------------------------------
# Application Configuration
# -------------------------------------------------------
app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-key-change-this"
)

app.config["DATABASE"] = os.path.join(
    app.instance_path,
    "candidates.db"
)

os.makedirs(app.instance_path, exist_ok=True)
# Initialize the database.
init_database(app)

# -------------------------------------------------------
# Home
# -------------------------------------------------------
@app.route("/")
def home():
    db = get_db()
    total_candidates = db.execute("SELECT COUNT(*) FROM candidates").fetchone()[0]
    return render_template("index.html",total_candidates=total_candidates)

# -------------------------------------------------------
# Add Candidate
# -------------------------------------------------------
@app.route("/add", methods=["GET", "POST"])
def add_candidate():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        role = request.form.get("role", "").strip()
        experience_value = request.form.get("experience", "").strip()
        if not all([name, email, phone, role, experience_value]):
            flash("All fields are required.", "error")
            return render_template("add_candidate.html")

        if len(name) < 3 or len(name) > 100:
            flash("Name must contain 3 to 100 characters.", "error")
            return render_template("add_candidate.html")

        if len(email) > 120 or "@" not in email:
            flash("Please enter a valid email address.", "error")
            return render_template("add_candidate.html")

        if len(phone) < 10 or len(phone) > 15:
            flash("Phone number must contain 10 to 15 characters.", "error")
            return render_template("add_candidate.html")

        if role not in [
            "Python Developer",
            "Django Developer",
            "Flask Developer",
            "Data Analyst",
            "Applied AI Engineer"
        ]:

            flash("Please select a valid job role.", "error")
            return render_template("add_candidate.html")

        try:
            experience = int(experience_value)
            if experience < 0 or experience > 50:
                raise ValueError
        except ValueError:
            flash("Experience must be between 0 and 50.", "error")
            return render_template("add_candidate.html")

        db = get_db()
        try:
            db.execute(
                """
                INSERT INTO candidates (name,email,phone,role,experience)
                VALUES (?, ?, ?, ?, ?)
                """,
                (name,email,phone,role,experience))
            db.commit()
            flash("Candidate added successfully!", "success")
            return redirect(url_for("candidates"))
        except sqlite3.IntegrityError:
            db.rollback()
            flash("This email address already exists.", "error")
    return render_template("add_candidate.html")

# -------------------------------------------------------
# View Candidates
# -------------------------------------------------------
@app.route("/candidates")
def candidates():
    db = get_db()
    records = db.execute(
        """
        SELECT *
        FROM candidates
        ORDER BY id DESC
        """
    ).fetchall()
    return render_template(
        "candidates.html",
        candidates=records
    )

# -------------------------------------------------------
# Search Candidates
# -------------------------------------------------------
@app.route("/search")
def search_candidates():

    search_term = request.args.get("q", "").strip()
    db = get_db()

    records = db.execute(
        """
        SELECT *
        FROM candidates
        WHERE name LIKE ?
           OR email LIKE ?
           OR role LIKE ?
        ORDER BY id DESC
        """,
        (
            f"%{search_term}%",
            f"%{search_term}%",
            f"%{search_term}%"
        )
    ).fetchall()

    return render_template(
        "candidates.html",
        candidates=records,
        search_term=search_term
    )

# -------------------------------------------------------
# Edit Candidate
# -------------------------------------------------------
@app.route("/edit/<int:candidate_id>", methods=["GET", "POST"])
def edit_candidate(candidate_id):

    db = get_db()

    candidate = db.execute("SELECT * FROM candidates WHERE id = ?",(candidate_id,)).fetchone()

    if candidate is None:
        abort(404)

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        role = request.form.get("role", "").strip()
        experience_value = request.form.get("experience", "").strip()

        if not all([name, email, phone, role, experience_value]):
            flash("All fields are required.", "error")
            return render_template("edit_candidate.html",candidate=candidate)

        if len(name) < 3 or len(name) > 100:
            flash("Name must contain 3 to 100 characters.", "error")
            return render_template("edit_candidate.html",candidate=candidate)

        if len(email) > 120 or "@" not in email:
            flash("Please enter a valid email address.", "error")
            return render_template("edit_candidate.html",candidate=candidate)

        if len(phone) < 10 or len(phone) > 15:
            flash("Phone number must contain 10 to 15 characters.", "error")
            return render_template("edit_candidate.html",candidate=candidate)

        if role not in [
            "Python Developer",
            "Django Developer",
            "Flask Developer",
            "Data Analyst",
            "Applied AI Engineer"
        ]:

            flash("Please select a valid job role.", "error")
            return render_template("edit_candidate.html",candidate=candidate)

        try:
            experience = int(experience_value)
            if experience < 0 or experience > 50:
                raise ValueError
        except ValueError:
            flash("Experience must be between 0 and 50.", "error")
            return render_template("edit_candidate.html",candidate=candidate)

        try:
            db.execute(
                """
                UPDATE candidates
                SET
                    name = ?,
                    email = ?,
                    phone = ?,
                    role = ?,
                    experience = ?
                WHERE id = ?
                """,
                (name,email,phone,role,experience,candidate_id)
            )
            db.commit()
            flash("Candidate updated successfully!", "success")
            return redirect(url_for("candidates"))
        except sqlite3.IntegrityError:
            db.rollback()
            flash("This email address is already used.", "error")
    return render_template("edit_candidate.html",candidate=candidate)

# -------------------------------------------------------
# Delete Candidate
# -------------------------------------------------------

@app.route("/delete/<int:candidate_id>", methods=["POST"])
def delete_candidate(candidate_id):

    db = get_db()
    cursor = db.execute("DELETE FROM candidates WHERE id = ?",(candidate_id,))

    db.commit()
    if cursor.rowcount == 0:
        abort(404)
    flash("Candidate deleted successfully!", "success")
    return redirect(url_for("candidates"))

# -------------------------------------------------------
# Database Information
# -------------------------------------------------------
@app.route("/database-info")
def database_info():

    db = get_db()
    tables = db.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
        """
    ).fetchall()

    return {"database": "SQLite","tables": [table["name"] for table in tables]}

# -------------------------------------------------------
# Error Handler
# -------------------------------------------------------
@app.errorhandler(404)
def not_found(error):
    return "Candidate or page not found.", 404

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("ITJobRadar - SQLite Candidate Management")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")
    print("Database:", app.config["DATABASE"])

    app.run(host="127.0.0.1",port=5001,debug=True)