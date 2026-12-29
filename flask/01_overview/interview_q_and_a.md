# Interview Q&A: Flask Overview

### 1. What is Flask?
A lightweight Python web framework for building websites and APIs.

### 2. Why is it called a microframework?
Its core is small. It has no built-in ORM or form validation, so you
add extensions as needed.

### 3. What are Flask's main dependencies?
Werkzeug handles requests, responses and routing. Jinja2 renders
templates.

### 4. What is WSGI?
Web Server Gateway Interface, the standard way a Python web server
communicates with a Python web application.

### 5. What does `Flask(__name__)` do?
It creates the application object. `__name__` helps Flask locate
resources such as templates and static files.

### 6. What is a route?
A mapping from a URL to a Python function, usually set with
`@app.route()`.

### 7. What is a view function?
The function that handles a request and returns the response.

### 8. What can a view function return?
A string, dictionary, list, response object, or a tuple with a status
code or headers. Dictionaries and lists become JSON.

### 9. Flask vs Django?
Flask is minimal and flexible. Django includes an ORM, admin panel and
authentication out of the box.

### 10. Flask vs FastAPI?
Flask is WSGI-based and relies on extensions for validation. FastAPI is
ASGI-based, with type-hint validation and automatic API docs.

### 11. Why not use `debug=True` in production?
The interactive debugger can let an attacker run code on your server,
and error pages expose internal details.

### 12. How do you run Flask in production?
Use a WSGI server such as Gunicorn (Linux) or Waitress (Windows or
Linux), not the built-in development server.