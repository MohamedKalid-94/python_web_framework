"""
=========================================================
Module 20: Flask SQLite Database
File: database.py
Purpose: Database connection and initialization
=========================================================
"""
import sqlite3
from flask import current_app, g

# -------------------------------------------------------
# Database Connection
# -------------------------------------------------------
def get_db():
    if "db" not in g:
        database_path = current_app.config["DATABASE"]
        g.db = sqlite3.connect(database_path)
        # Return records as dictionary-like Row objects.
        g.db.row_factory = sqlite3.Row
        # Enforce foreign key constraints.
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

# -------------------------------------------------------
# Close Database Connection
# -------------------------------------------------------
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

# -------------------------------------------------------
# Create Database Tables
# -------------------------------------------------------
def init_db():
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT NOT NULL,
            role TEXT NOT NULL,
            experience INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    db.commit()

# -------------------------------------------------------
# Register Database Functions
# -------------------------------------------------------
def init_app(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        init_db()