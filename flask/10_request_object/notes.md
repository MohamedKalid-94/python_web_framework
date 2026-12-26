
# Flask Request Object – Notes

## 1. What is the request object?

The Flask `request` object contains information about the HTTP request sent by a client to the Flask application.

For example, when a user:

- Opens a webpage.
- Submits a form.
- Sends JSON data.
- Searches for a job.
- Sends request headers.

Flask provides the incoming request information through the `request` object.

## 2. Importing request

```python
from flask import Flask, request

app = Flask(__name__)
```

`request` is a Flask-provided object that represents the current request.

It is available while Flask is handling a request.

## 3. request.method

Returns the HTTP method used by the client.

```python
@app.route("/method", methods=["GET", "POST"])
def method_info():
    return {
        "method": request.method
    }
```

Possible values:

- GET
- POST
- PUT
- PATCH
- DELETE

## 4. request.args

Used to access query parameters from the URL.

Example URL:

`http://127.0.0.1:5001/search?keyword=python&location=chennai`

```python
@app.route("/search")
def search():
    keyword = request.args.get("keyword")
    location = request.args.get("location")

    return {
        "keyword": keyword,
        "location": location
    }
```

Output:

```json
{
    "keyword": "python",
    "location": "chennai"
}
```

Important:

`request.args` is used for URL query parameters, not form data.

## 5. request.form

Used to access form data submitted using POST.

```python
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    return {
        "username": username,
        "message": "Login data received"
    }
```

HTML form:

```html
<form action="/login" method="POST">
    <input type="text" name="username">
    <input type="password" name="password">
    <button type="submit">Login</button>
</form>
```

## 6. request.json

Used to access JSON data sent by a client.

```python
@app.route("/api/user", methods=["POST"])
def create_user():
    data = request.get_json(silent=True) or {}

    return {
        "received_data": data
    }
```

Example JSON:

```json
{
    "name": "Kalid",
    "role": "Developer"
}
```

Note: `request.json` is a property that parses JSON when the request has an appropriate JSON content type. `request.get_json()` provides additional parsing options.

## 7. request.headers

Used to access HTTP request headers.

```python
@app.route("/headers")
def headers():
    user_agent = request.headers.get("User-Agent")

    return {
        "user_agent": user_agent
    }
```

Common headers:

- Content-Type
- Authorization
- User-Agent
- Accept

## 8. request.path

Returns the URL path without the domain and query string.

```python
@app.route("/path-info")
def path_info():
    return {
        "path": request.path
    }
```

Example:

`/path-info`

## 9. request.url

Returns the complete URL of the current request.

```python
@app.route("/url-info")
def url_info():
    return {
        "url": request.url
    }
```

## 10. request.remote_addr

Returns the remote address associated with the incoming connection.

```python
@app.route("/client-info")
def client_info():
    return {
        "ip_address": request.remote_addr
    }
```

Note: Behind a reverse proxy, this may be the proxy address unless proxy handling is configured correctly. Do not blindly trust forwarded IP headers.

## 11. request.is_json

Checks whether the incoming request has a JSON content type.

```python
@app.route("/check-json", methods=["POST"])
def check_json():
    return {
        "is_json": request.is_json
    }
```

## 12. Important comparison

| Attribute | Purpose |
|---|---|
| request.method | HTTP method |
| request.args | URL query parameters |
| request.form | Submitted form data |
| request.json | Parsed JSON data |
| request.headers | HTTP headers |
| request.path | URL path |
| request.url | Complete request URL |
| request.remote_addr | Remote connection address |
| request.is_json | Checks JSON content type |

## 13. Important Interview Point

The Flask `request` object is context-local. It represents the request currently being handled and should be accessed inside an active request context.

You generally should not try to use it directly outside a request handler.
