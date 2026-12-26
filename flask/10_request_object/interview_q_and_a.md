
# Module 10: Flask Request Object – Interview Questions

## Beginner Questions

### 1. What is the Flask request object?

**Answer:** The request object contains information about the HTTP request received from a client, such as method, headers, query parameters, form data, and JSON data.

### 2. How do you import the request object?

**Answer:**

```python
from flask import request
```

### 3. What is the purpose of request.method?

**Answer:** It returns the HTTP method used by the client, such as GET, POST, PUT, PATCH, or DELETE.

### 4. What is request.args?

**Answer:** It is used to access query parameters passed through the URL.

Example:

```python
keyword = request.args.get("keyword")
```

### 5. What is request.form?

**Answer:** It is used to access form data submitted by the client, typically through a POST request.

## Intermediate Questions

### 6. What is the difference between request.args and request.form?

**Answer:**

- `request.args` accesses URL query parameters.
- `request.form` accesses submitted form fields.

### 7. What is request.json?

**Answer:** It is a property that provides parsed JSON data from a request with a JSON content type.

### 8. What is request.headers?

**Answer:** It provides access to HTTP headers sent by the client.

### 9. What is request.path?

**Answer:** It returns the path portion of the requested URL.

### 10. What is request.url?

**Answer:** It returns the complete URL of the current request.

## Advanced Questions

### 11. What is request.is_json?

**Answer:** It checks whether the request has a JSON content type.

### 12. What is request.remote_addr?

**Answer:** It returns the remote address associated with the incoming connection. When proxies are involved, additional configuration may be required to identify the original client correctly.

### 13. Can we access the request object outside a route function?

**Answer:** Not normally. The request object requires an active request context. Accessing it outside that context can raise a `RuntimeError`.

### 14. What happens if you access a missing query parameter using request.args.get()?

**Answer:** It returns `None` by default, or the fallback value if one is supplied.

Example:

```python
keyword = request.args.get("keyword", "Python")
```

### 15. Why should we avoid returning passwords from a Flask route?

**Answer:** Passwords are sensitive information. They should never be exposed in API responses or logs. Applications should use secure password hashing and authentication practices.
