
# Module 14: Flask Redirects and Error Handling – Interview Questions

## Beginner Questions

### 1. What is a redirect in Flask?

**Answer:** A redirect sends a response instructing the browser to navigate to another URL.

### 2. Which function is used to redirect users?

**Answer:**

```python
from flask import redirect

return redirect("/home")
```

### 3. What is url_for()?

**Answer:** It generates a URL using a Flask endpoint name and optional route parameters.

### 4. What is abort()?

**Answer:** It stops normal request processing and raises an HTTP error such as 404 or 403.

### 5. What is a 404 error?

**Answer:** HTTP 404 means the requested resource was not found.

## Intermediate Questions

### 6. What is the difference between redirect() and url_for()?

**Answer:**
- `redirect()` creates a redirect response.
- `url_for()` generates a URL for a Flask endpoint.

They are commonly used together.

### 7. What is a custom error handler?

**Answer:** A function registered with `@app.errorhandler()` that defines how Flask responds to a particular HTTP error or exception.

### 8. What is the difference between 301 and 302?

**Answer:** 301 indicates a permanent redirect, whereas 302 indicates a temporary redirect.

### 9. What is the Post/Redirect/Get pattern?

**Answer:** It is a pattern where a successful POST request redirects the browser to a GET route, helping avoid accidental duplicate submissions.

### 10. How do you create a custom 404 page?

**Answer:**

```python
@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404
```

## Advanced Questions

### 11. What is the difference between 302 and 307?

**Answer:** Both are temporary redirects. A 307 explicitly preserves the original HTTP method and request body.

### 12. What is the difference between 303 and 307?

**Answer:** A 303 directs the client to retrieve the target using GET. A 307 preserves the original request method.

### 13. How do you handle Python exceptions in Flask?

**Answer:** Use Python's try-except blocks to catch expected exceptions and return appropriate responses.

### 14. What is the purpose of a 500 error handler?

**Answer:** It provides a controlled response for internal server errors instead of exposing technical details to the user.

### 15. Why should we not expose the Flask debugger in production?

**Answer:** The interactive debugger can reveal sensitive application information and may create serious security risks if exposed.
