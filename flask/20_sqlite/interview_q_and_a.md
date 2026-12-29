# Interview Q&A: SQLite in Flask

### 1. What is SQLite?
A serverless database stored in a single file.

### 2. What is SQL injection?
User input changing the meaning of a query.

### 3. How do you prevent it?
Use parameterized queries.

### 4. Why one connection per request?
It avoids sharing a connection between requests and ensures cleanup.

### 5. When is SQLite not enough?
With many concurrent writes or several app servers. Use a database such
as PostgreSQL.