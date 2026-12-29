# Interview Q&A: SQLAlchemy

### 1. What is an ORM?
A layer that lets you work with database rows as objects.

### 2. What is a session?
It tracks object changes and manages the transaction.

### 3. `add()` vs `commit()`?
`add()` registers an object. `commit()` writes the changes permanently.

### 4. What is the N+1 query problem?
One query loads a list, then one more runs for each item's related data.
Eager loading fixes it.

### 5. When would you write raw SQL?
For complex or performance-critical queries, still with parameters.