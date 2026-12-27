
# Flask Cookies – Notes

## 1. What are cookies?

Cookies are small pieces of data that a website asks the browser to store.

The browser sends matching cookies back to the website in subsequent requests.

Examples:

- Remembering user preferences
- Remembering a selected language
- Storing a non-sensitive preference
- Maintaining certain authentication-related identifiers

## 2. How do cookies work?

The basic flow:

1. Browser sends a request to Flask.
2. Flask creates a response.
3. Flask adds a cookie to the response.
4. Browser stores the cookie.
5. Browser sends the cookie with future matching requests.
6. Flask reads the cookie.

## 3. Import required functions

```python
from flask import Flask, request, make_response
```

- `Flask`: creates the application.
- `request`: reads incoming request information.
- `make_response`: creates a response object that can be modified.

## 4. Creating a cookie

Use `make_response()` and `set_cookie()`.

```python
@app.route("/set-cookie")
def set_cookie():

    response = make_response("Cookie created")

    response.set_cookie(
        "username",
        "Kalid"
    )

    return response
```

Here:

- `username` is the cookie name.
- `Kalid` is the cookie value.

## 5. Reading cookies

Use `request.cookies`.

```python
@app.route("/get-cookie")
def get_cookie():

    username = request.cookies.get("username")

    return {
        "username": username
    }
```

If the cookie does not exist, `.get()` returns `None`.

## 6. Updating a cookie

Set a cookie again using the same name and matching cookie scope.

```python
@app.route("/update-cookie")
def update_cookie():

    response = make_response("Cookie updated")

    response.set_cookie(
        "username",
        "Mohamed"
    )

    return response
```

The browser replaces the existing cookie with the same name, domain, and path.

## 7. Deleting a cookie

Use `delete_cookie()`.

```python
@app.route("/delete-cookie")
def delete_cookie():

    response = make_response("Cookie deleted")

    response.delete_cookie("username")

    return response
```

The deletion must use the same cookie scope, particularly its path and domain, to target the correct cookie.

## 8. Cookie expiration

The `max_age` option specifies how long a cookie should live, in seconds.

```python
response.set_cookie(
    "username",
    "Kalid",
    max_age=3600
)
```

This cookie expires after one hour.

Another option is `expires`, which accepts an expiration date/time.

If neither is supplied, the cookie is generally a browser-session cookie.

## 9. Important cookie options

```python
response.set_cookie(
    "username",
    "Kalid",
    max_age=3600,
    httponly=True,
    secure=True,
    samesite="Lax"
)
```

| Option | Purpose |
|---|---|
| max_age | Cookie lifetime in seconds |
| expires | Expiration date/time |
| httponly | Prevents JavaScript access |
| secure | Sends cookie only over HTTPS |
| samesite | Controls cross-site cookie sending |
| path | Restricts the URL path where the cookie is sent |
| domain | Restricts the domain where the cookie is sent |

Important:

- Use `secure=True` in HTTPS production environments.
- `HttpOnly` helps reduce exposure to JavaScript-based cookie theft.
- `SameSite` helps mitigate certain cross-site request forgery scenarios.
- Cookies are not automatically encrypted or confidential.
- Do not store passwords or sensitive personal information directly in cookies.

## 10. Reading all cookies

```python
@app.route("/all-cookies")
def all_cookies():

    return {
        "cookies": request.cookies.to_dict()
    }
```

## 11. Cookies vs Sessions

| Cookies | Sessions |
|---|---|
| Stored in the browser | Flask's default session data is stored in a signed cookie in the browser |
| Read using request.cookies | Read using session |
| Can be created with set_cookie() | Managed using Flask's session interface |
| Application controls individual cookie values | Flask manages session data and signing |

Important: Flask's default session is cookie-based. Its contents are signed to detect tampering, but are not encrypted. Do not put confidential data in the default session cookie.

## 12. Real-world example

A job portal might use cookies to remember:

- Preferred job location
- Preferred job category
- Language preference
- Theme preference

For example, ITJobRadar could remember a visitor's preferred location as Chennai.

## 13. Important security practices

1. Never store passwords directly in cookies.
2. Use HTTPS in production.
3. Set HttpOnly for cookies that JavaScript does not need to access.
4. Configure SameSite appropriately.
5. Set reasonable expiration times.
6. Validate cookie values before trusting them.
7. Avoid storing sensitive information in browser cookies.
