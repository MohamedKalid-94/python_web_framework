
# Module 20: Flask SQLite Database – Notes

## 1. What is SQLite?

SQLite is a lightweight relational database management system.

It stores database information in a single file.

Features:

- Serverless database
- No separate database server
- Lightweight
- Easy to configure
- Supports SQL
- Suitable for learning and many small applications

Example database file:

candidates.db

## 2. What is a relational database?

A relational database stores data in tables.

Example: candidates table

| id | name | email | role |
|---|---|---|---|
| 1 | Kalid | kalid@example.com | Python Developer |
| 2 | John | john@example.com | Data Analyst |

## 3. Database terminology

- Database: Collection of related data.
- Table: Stores related records.
- Row: One record.
- Column: One field.
- Primary key: Uniquely identifies a record.
- Foreign key: References a key in another table.
- Query: SQL instruction sent to a database.

## 4. SQLite in Python

Python provides the sqlite3 module.

```python
import sqlite3

connection = sqlite3.connect("candidates.db")
```

## 5. Create a table

```sql
CREATE TABLE IF NOT EXISTS candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    role TEXT NOT NULL
);
```

## 6. Insert records

```python
cursor.execute(
    """
    INSERT INTO candidates (name, email, role)
    VALUES (?, ?, ?)
    """,
    ("Kalid", "kalid@example.com", "Python Developer")
)

connection.commit()
```

## 7. Retrieve records

```python
cursor.execute("SELECT * FROM candidates")

records = cursor.fetchall()
```

## 8. Retrieve one record

```python
cursor.execute(
    "SELECT * FROM candidates WHERE id = ?",
    (1,)
)

record = cursor.fetchone()
```

## 9. Update records

```python
cursor.execute(
    """
    UPDATE candidates
    SET role = ?
    WHERE id = ?
    """,
    ("Senior Python Developer", 1)
)

connection.commit()
```

## 10. Delete records

```python
cursor.execute(
    "DELETE FROM candidates WHERE id = ?",
    (1,)
)

connection.commit()
```

## 11. Parameterized queries

Use placeholders instead of concatenating user input into SQL.

Correct:

```python
cursor.execute(
    "SELECT * FROM candidates WHERE email = ?",
    (email,)
)
```

Avoid:

```python
query = (
    "SELECT * FROM candidates WHERE email = '"
    + email
    + "'"
)

cursor.execute(query)
```

Parameterized queries help prevent SQL injection.

## 12. Row factory

By default, SQLite returns rows as tuples.

```python
connection.row_factory = sqlite3.Row
```

Now records can be accessed by column name:

```python
record["name"]
record["email"]
```

## 13. Database transactions

Use commit() to save changes.

```python
connection.commit()
```

Use rollback() to undo uncommitted changes.

```python
connection.rollback()
```

## 14. Database connection closing

Close connections after database operations.

```python
connection.close()
```

In Flask, use application context and teardown functions to manage connections.

## 15. Common SQL commands

| SQL | Purpose |
|---|---|
| CREATE TABLE | Create a table |
| INSERT INTO | Insert records |
| SELECT | Retrieve records |
| UPDATE | Modify records |
| DELETE | Delete records |
| WHERE | Filter records |
| ORDER BY | Sort records |
| LIKE | Search text patterns |
| COUNT | Count records |
| DROP TABLE | Delete a table |

## 16. Flask database connection pattern

```python
from flask import g

def get_db():

    if "db" not in g:

        g.db = sqlite3.connect("candidates.db")

        g.db.row_factory = sqlite3.Row

    return g.db
```

Close it when the application context ends:

```python
@app.teardown_appcontext
def close_db(error=None):

    db = g.pop("db", None)

    if db is not None:
        db.close()
```

## 17. CRUD operations

CRUD stands for:

- Create: Insert a record.
- Read: Retrieve records.
- Update: Modify a record.
- Delete: Remove a record.

## 18. Important security practices

1. Always use parameterized SQL queries.
2. Never concatenate user input into SQL.
3. Validate input before inserting records.
4. Enforce database constraints.
5. Handle database exceptions.
6. Close database connections.
7. Use transactions for related changes.
8. Do not expose database error details to users.
9. Back up important database files.
10. Restrict access to database files.
