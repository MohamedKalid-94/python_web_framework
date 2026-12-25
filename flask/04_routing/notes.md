
# Flask Routing – Notes

## 1. What is Routing?

Routing is the process of connecting a URL to a Python function.

When a user visits a URL, Flask identifies the matching route
and executes its associated function.

Example:

    http://127.0.0.1:5001/about

Flask executes the function registered for /about.

## 2. The @app.route() Decorator

The route decorator registers a URL rule with the Flask application.

Example:

    @app.route("/")
    def home():
        return "Welcome Home"

Here:
- @app.route("/") registers the root URL.
- home() is the route function.
- return sends the response to the browser.

## 3. Multiple Routes

A Flask application can have multiple routes.

    @app.route("/")
    def home():
        return "Home Page"

    @app.route("/about")
    def about():
        return "About Page"

    @app.route("/contact")
    def contact():
        return "Contact Page"

Each URL maps to a different function.

## 4. Route Function

A route function is the Python function executed when its
registered URL is requested.

Example:

    @app.route("/profile")
    def profile():
        return "User Profile"

## 5. Returning Responses

A route can return different response types.

String:

    return "Hello Flask"

HTML:

    return "<h1>Welcome</h1>"

JSON-compatible dictionary:

    return {"status": "success"}

Flask automatically converts supported return values into
HTTP responses.

## 6. Route Endpoint Names

By default, Flask uses the route function's name as its endpoint.

Example:

    @app.route("/about")
    def about():
        return "About Page"

The default endpoint is "about".

You can also provide a custom endpoint:

    @app.route("/company", endpoint="company_page")
    def about():
        return "Company Page"

## 7. Trailing Slashes

These two routes behave differently:

    @app.route("/projects/")
    def projects():
        return "Projects"

Flask treats /projects/ as the canonical URL and redirects
a request to /projects to /projects/.

For a route without a trailing slash:

    @app.route("/services")
    def services():
        return "Services"

A request to /services/ normally results in a 404 error.

## 8. Common Routing Errors

### 404 Not Found
The requested URL does not match a registered route.

### Endpoint Already Exists
Two view functions use the same endpoint name.

### Method Not Allowed
The route does not allow the HTTP method used by the request.
We will study HTTP methods in Module 07.

## 9. Important Points

- Routing connects URLs to functions.
- @app.route() registers URL rules.
- Each route can have a different response.
- Function names become default endpoint names.
- Routes are case-sensitive.
- Flask's development server handles incoming requests.
