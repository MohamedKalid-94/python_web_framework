
# Module 04 – Flask Routing Interview Questions

## Beginner Level

### 1. What is routing in Flask?

Routing connects a URL to a Python function.
When a matching URL is requested, Flask executes that function.

### 2. What is the purpose of @app.route()?

It registers a URL rule with the Flask application and
connects that URL to a view function.

### 3. Can a Flask application have multiple routes?

Yes. A Flask application can register multiple routes,
each associated with its own view function.

### 4. What is a view function?

A view function is the Python function executed when
a matching route is requested.

### 5. What happens if a requested URL is not registered?

Flask returns a 404 Not Found response by default.

## Intermediate Level

### 6. What is an endpoint in Flask?

An endpoint is the internal name used to identify a route.
By default, Flask uses the view function's name.

### 7. Can we define a custom endpoint?

Yes.

    @app.route("/company", endpoint="company_page")
    def company():
        return "Company"

### 8. What is the difference between /about and /about/?

They are different URL rules. A route ending with a slash
normally redirects requests without the slash to its canonical
URL. A route without a slash normally does not accept the
trailing-slash version.

### 9. Can a Flask route return JSON?

Yes. A route can return a dictionary or list containing
JSON-compatible data, and Flask converts it into a response.

### 10. How can you see registered routes?

Use:

    app.url_map

Or iterate through:

    app.url_map.iter_rules()

## Practical Interview Task

Create a Flask application with:

1. Home route
2. About route
3. Contact route
4. Courses route
5. Health route

Each route must return a different response.
