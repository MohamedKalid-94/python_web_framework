# Interview Q&A: Sessions

### 1. What is a session?
Per-user data kept across requests.

### 2. Why is `SECRET_KEY` needed?
It signs the session cookie so tampering can be detected.

### 3. Is Flask's default session encrypted?
No. It is signed only.

### 4. What if the secret key leaks?
An attacker can forge sessions. Replace the key immediately.

### 5. What is a server-side session?
The data stays on the server, such as in Redis, and the cookie holds
only an ID.

### 6. What does `session.permanent` do?
It applies `PERMANENT_SESSION_LIFETIME` instead of ending when the
browser session ends.