# Interview Q&A: Configuration

### 1. Why separate configuration from code?
The same code can run in different environments.

### 2. Why not commit `.env`?
It can contain secrets, and Git history keeps them.

### 3. What does `from_object()` load?
Only attributes whose names are uppercase.

### 4. What if a secret is committed?
Rotate it immediately. Deleting the file alone is not enough.

### 5. How are secrets handled in production?
Through the platform's environment settings or a secret manager.