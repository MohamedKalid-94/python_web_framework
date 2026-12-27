
# Module 13: Flask Sessions – Interview Questions

## Beginner Questions

### 1. What is a session?

**Answer:** A session is a mechanism for maintaining user-specific information across multiple HTTP requests.

### 2. Why do we need sessions?

**Answer:** HTTP is stateless. Sessions help applications remember information such as login status, user preferences, and shopping cart details.

### 3. How do you import the session object?

**Answer:**

```python
from flask import session
```

### 4. Why do we need a secret key in Flask?

**Answer:** Flask uses the secret key to sign its default session cookie and detect unauthorized modifications.

### 5. How do you create a session variable?

**Answer:**

```python
session["username"] = "Kalid"
```

## Intermediate Questions

### 6. How do you read session data?

**Answer:**

```python
username = session.get("username")
```

### 7. How do you update a session value?

**Answer:**

```python
session["role"] = "Senior Developer"
```

### 8. How do you remove one session variable?

**Answer:**

```python
session.pop("username", None)
```

### 9. How do you clear all session values?

**Answer:**

```python
session.clear()
```

### 10. How do you check whether a user is logged in?

**Answer:**

```python
if session.get("logged_in"):
    print("User is logged in")
```

## Advanced Questions

### 11. What is the difference between cookies and Flask sessions?

**Answer:** Cookies are browser-stored data. Flask's default session mechanism stores session data in a signed browser cookie and provides a convenient Python interface to access it.

### 12. Is Flask session data encrypted?

**Answer:** No. Flask's default session data is signed but not encrypted. Users may be able to inspect its contents.

### 13. What is session.permanent?

**Answer:** It marks the session as permanent, allowing Flask to apply the configured permanent session lifetime to its cookie.

### 14. What happens if the secret key changes?

**Answer:** Existing session cookies signed with the old key will generally fail validation and the session data will no longer be available.

### 15. How do you protect session cookies?

**Answer:** Use a strong secret key, HTTPS, HttpOnly, appropriate SameSite settings, sensible expiration, and avoid storing confidential data in the default session cookie.
