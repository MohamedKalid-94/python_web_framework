# Interview Q&A: Logging

### 1. Why use logging instead of `print()`?
It has levels, formatting and multiple destinations.

### 2. What is log rotation?
Starting a new file at a limit so logs don't fill the disk.

### 3. What does `logger.exception()` do?
Inside an `except` block, it logs an error with the traceback.

### 4. What should never be logged?
Passwords, tokens, keys and sensitive personal data.

### 5. How are logs handled in containers?
Usually written to standard output and collected by the platform.