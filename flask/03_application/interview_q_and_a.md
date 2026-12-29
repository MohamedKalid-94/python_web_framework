# Interview Q&A: Flask Application

### 1. What is the Flask application object?
An instance of the `Flask` class. It is the WSGI application and holds
routes and configuration.

### 2. What is `app.config`?
A dictionary-like object that stores settings.

### 3. What is `current_app`?
A proxy to the application handling the current request. It is available
inside an application context.

### 4. `app.route` vs `app.add_url_rule`?
Both register URLs. `route` is the decorator form, which calls
`add_url_rule` internally.

### 5. Why use `if __name__ == "__main__"`?
So the server starts only when the file is run directly, not when it is
imported.

### 6. What does `host="0.0.0.0"` do?
It listens on all network interfaces, so other machines can connect.