
# Flask Redirects and Error Handling – Notes

## 1. What is a redirect?

A redirect tells the browser to navigate to another URL.

For example:

- After login, redirect to the dashboard.
- After logout, redirect to the home page.
- After submitting a form, redirect to a success page.
- When a page moves, redirect to its new URL.

## 2. Import redirect and url_for

```python
from flask import Flask, redirect, url_for

app = Flask(__name__)
```

- `redirect()` sends a redirect response to the browser.
- `url_for()` generates a URL from a Flask endpoint.

## 3. Basic redirect

```python
@app.route("/home")
def home():

    return "Welcome Home"


@app.route("/go-home")
def go_home():

    return redirect("/home")
```

When a user visits `/go-home`, the browser navigates to `/home`.

## 4. Redirect using url_for()

```python
@app.route("/dashboard")
def dashboard():

    return "Welcome to Dashboard"


@app.route("/go-dashboard")
def go_dashboard():

    return redirect(url_for("dashboard"))
```

`url_for()` uses the endpoint name, which defaults to the route function name.

This is generally better than hardcoding URLs.

## 5. HTTP redirect status codes

| Status code | Meaning |
|---|---|
| 301 | Permanent redirect |
| 302 | Temporary redirect |
| 303 | See Other; commonly used after POST |
| 307 | Temporary redirect preserving the HTTP method |
| 308 | Permanent redirect preserving the HTTP method |

Example:

```python
return redirect(
    url_for("dashboard"),
    code=302
)
```

Important:

- 301 and 308 indicate permanent redirects.
- 302 and 307 indicate temporary redirects.
- 303 directs the browser to retrieve the target using GET.
- 307 and 308 preserve the original request method.

## 6. Post/Redirect/Get pattern

After a successful POST request, redirect the browser to a GET route.

```python
@app.route("/submit", methods=["POST"])
def submit():

    # Process form data

    return redirect(
        url_for("success"),
        code=303
    )


@app.route("/success")
def success():

    return "Submitted successfully"
```

This helps prevent accidental duplicate form submissions when a user refreshes the result page.

## 7. What is error handling?

Error handling is the process of managing errors that occur during application execution or request processing.

Common HTTP errors:

| Status code | Meaning |
|---|---|
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 500 | Internal Server Error |

## 8. Using abort()

Flask provides `abort()` to stop request processing and return an HTTP error.

```python
from flask import abort

@app.route("/admin")
def admin():

    abort(403)
```

The browser receives a 403 Forbidden response.

## 9. Custom 404 error handler

```python
@app.errorhandler(404)
def page_not_found(error):

    return "Page not found", 404
```

This handles HTTP 404 errors.

## 10. Custom 500 error handler

```python
@app.errorhandler(500)
def internal_server_error(error):

    return "Something went wrong", 500
```

This handles unhandled internal server errors.

Production applications should log technical details securely and display a generic message to users.

## 11. Custom HTML error pages

```python
@app.errorhandler(404)
def page_not_found(error):

    return render_template("404.html"), 404
```

You can create an HTML page in the templates folder and render it when an error occurs.

## 12. Handling Python exceptions

Use try-except for expected runtime errors.

```python
@app.route("/divide/<int:a>/<int:b>")
def divide(a, b):

    try:
        result = a / b

        return {
            "result": result
        }

    except ZeroDivisionError:
        return {
            "error": "Cannot divide by zero"
        }, 400
```

## 13. Difference between abort() and errorhandler()

| abort() | errorhandler() |
|---|---|
| Raises an HTTP exception | Registers a handler for an error |
| Stops normal request processing | Defines the response for an error |
| Can trigger a custom error handler | Customizes the error response |

## 14. Important security practices

- Never display stack traces to ordinary users.
- Avoid exposing internal file paths and database details.
- Log unexpected exceptions securely.
- Use correct HTTP status codes.
- Do not catch every exception without logging or handling it properly.
- Never expose Flask's interactive debugger in production.
