# Interview Q&A: Authentication

### 1. Why hash passwords instead of encrypting them?
Hashing is one-way, so there is no key that reveals the passwords.

### 2. What is a salt?
Random data added before hashing, so equal passwords give different
hashes.

### 3. Authentication vs authorization?
The first checks identity. The second checks permissions.

### 4. What does `user_loader` do?
It loads the user from the ID stored in the session.

### 5. Why validate `next`?
To prevent an open redirect to another site.

### 6. Session vs JWT?
A session relies on a cookie managed by the app. A JWT is a signed token
the client sends, and it is harder to revoke before expiry.