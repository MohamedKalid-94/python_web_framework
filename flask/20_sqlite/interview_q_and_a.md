
# Module 20: Flask SQLite Database – Interview Questions

## Beginner Questions

### 1. What is SQLite?

SQLite is a lightweight relational database that stores information in a single file.

### 2. What is sqlite3?

sqlite3 is Python's built-in module for working with SQLite databases.

### 3. What is a primary key?

A primary key uniquely identifies each record in a database table.

### 4. What is a database table?

A table stores related information in rows and columns.

### 5. What does sqlite3.connect() do?

It opens a connection to an SQLite database, creating the database file if it does not exist.

## Intermediate Questions

### 6. What is a cursor?

A cursor is an object used to execute SQL statements and retrieve query results.

### 7. What is commit()?

It saves changes made during a database transaction.

### 8. What is rollback()?

It undoes uncommitted changes in the current transaction.

### 9. What is the purpose of fetchone()?

It retrieves one row from a query result.

### 10. What is the purpose of fetchall()?

It retrieves all remaining rows from a query result.

### 11. Why use parameterized queries?

They separate SQL instructions from user-supplied values and help prevent SQL injection.

### 12. What is sqlite3.Row?

It is a row factory that allows database values to be accessed using column names or numeric indexes.

## Advanced Questions

### 13. What is a database transaction?

A transaction is a group of database operations treated as a logical unit of work.

### 14. What does AUTOINCREMENT do?

It makes SQLite automatically generate an increasing integer primary key value.

### 15. What is a UNIQUE constraint?

It prevents duplicate values in a column or combination of columns.

### 16. What is the difference between DELETE and DROP?

DELETE removes rows from a table. DROP TABLE removes the table itself.

### 17. What is SQL injection?

SQL injection is an attack in which malicious input changes the intended SQL query.

### 18. What is the purpose of Flask's g object?

It stores data during the current application context, such as a database connection.

### 19. Why close database connections?

To release database resources and avoid unnecessary open connections.

### 20. What is the difference between SQLite and SQLAlchemy?

SQLite is a database engine. SQLAlchemy is a Python SQL toolkit and ORM that can work with SQLite and other database engines.

### 21. When is SQLite suitable?

It is useful for learning, local applications, prototypes, embedded applications, and some small deployments.

### 22. When might PostgreSQL be more appropriate?

For applications needing concurrent write workloads, centralized database management, advanced database capabilities, or larger multi-user deployments.
