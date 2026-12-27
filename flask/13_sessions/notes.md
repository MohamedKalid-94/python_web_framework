
# Flask Sessions – Notes

## 1. What is a session?

A session is a mechanism used to maintain user-specific information across multiple HTTP requests.

HTTP is stateless. This means that each request is independent by default.

Sessions help applications remember information such as:

- Whether a user is logged in.
- The user's username.
- Shopping cart information.
- User preferences.
- Temporary workflow information.

## 2. What is the Flask session object?

Flask provides a `session` object to store and retrieve session data.

Import it using:

```python
from flask import Flask, session
```

Example:

```python
app = Flask(__name__)

app.secret_key = "development-secret-key"

@app.route("/set-session")
def set_session():

    session["username"] = "Kalid"

    return "Session created"
```

## 3. Why do we need a secret key?

Flask uses the secret key to cryptographically sign its default session cookie.

This helps Flask detect if the session data has been modified.

Example:

```python
app.config["SECRET_KEY"] = "your-secret-key"
```

Important:

- Never expose a production secret key.
- Never commit real secret keys to GitHub.
- Use a strong, randomly generated secret key.
- Store the key in an environment variable.
- The default Flask session cookie is signed, not encrypted.

## 4. Setting session values

```python
@app.route("/login")
def login():

    session["username"] = "Kalid"
    session["role"] = "Developer"

    return "Login successful"
```

Session values are stored as key-value pairs.

## 5. Reading session values

```python
@app.route("/profile")
def profile():

    username = session.get("username")

    return {
        "username": username
    }
```

If the key does not exist, `.get()` returns `None` by default.

You can also provide a default value:

```python
username = session.get("username", "Guest")
```

## 6. Updating session values

Assign a new value to the same key.

```python
session["role"] = "Senior Developer"
```

## 7. Removing an individual session value

Use `pop()`.

```python
session.pop("username", None)
```

The second argument prevents a KeyError if the key does not exist.

## 8. Clearing all session values

Use `session.clear()`.

```python
@app.route("/logout")
def logout():

    session.clear()

    return "Logged out successfully"
```

## 9. Checking whether a user is logged in

```python
@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return "Please log in first", 401

    return f"Welcome {session['username']}"
```

This is a simple demonstration. Real applications should use a proper authentication system.

## 10. Session expiration

Flask's default session cookie is generally a browser-session cookie.

You can configure permanent sessions:

```python
session.permanent = True
```

Then configure the expiration period:

```python
from datetime import timedelta

app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(minutes=30)
```

The permanent session lifetime controls how long the browser should retain the session cookie.

It does not make Flask's default cookie session server-side or provide a server-enforced idle timeout.

## 11. Flask session configuration

```python
app.config.update(
    SECRET_KEY="your-secret-key",
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_SAMESITE="Lax"
)
```

For local HTTP practice, `SESSION_COOKIE_SECURE` may be set to `False`. Use `True` in production over HTTPS.

## 12. Cookies vs Sessions

| Cookies | Flask default sessions |
|---|---|
| Stored in browser | Session data is stored in a signed browser cookie |
| Read through request.cookies | Read through session |
| Can store arbitrary cookie values | Store serializable session values |
| Not automatically signed | Cryptographically signed |
| Not automatically encrypted | Not encrypted by default |

Important: Flask's default session cookie is signed, not encrypted. Users may be able to inspect its contents. Never store passwords, private tokens, or confidential data in it.

## 13. Real-world example

An ITJobRadar user logs in.

Flask stores:

```python
session["username"] = "Kalid"
session["role"] = "Candidate"
session["logged_in"] = True
```

When the user visits the dashboard, Flask checks the session and displays the relevant information.

When the user logs out:

```python
session.clear()
```

The session data is cleared.

## 14. Important security practices

1. Use a strong secret key.
2. Keep the secret key outside source code.
3. Use HTTPS in production.
4. Set HttpOnly and appropriate SameSite cookie options.
5. Do not store passwords in session data.
6. Clear the session during logout.
7. Validate authorization on the server for protected routes.
8. Remember that signing does not encrypt session data.
