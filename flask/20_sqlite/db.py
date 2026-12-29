"""Database helpers for Module 20."""

import sqlite3
from pathlib import Path

from flask import g

BASE_DIR = Path(__file__).parent
DATABASE = BASE_DIR / "students.db"


def load_sql(filename):
    """Read one SQL file from the sql folder."""
    return (BASE_DIR / "sql" / filename).read_text(encoding="utf-8")


def get_db():
    """Open one connection per request and reuse it."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row  # access columns by name
    return g.db


def close_db(error=None):
    """Close the connection when the request ends."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the table if it does not exist."""
    get_db().executescript(load_sql("schema.sql"))