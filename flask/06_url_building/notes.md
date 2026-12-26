
# Flask URL Building – Notes

## 1. What is URL Building?

URL building means generating URLs dynamically instead of
manually writing URL strings.

Flask provides the url_for() function for this purpose.

## 2. What is url_for()?

url_for() generates a URL using a Flask endpoint name.

Import:

    from flask import url_for

Example:

    @app.route("/")
    def home():
        return "Home"

    @app.route("/about")
    def about():
        return "About"

    url_for("home")
    url_for("about")

Generated URLs:

    /
    /about

## 3. Default Endpoint Name

By default, the endpoint name is the route function name.

Example:

    @app.route("/profile")
    def profile():
        return "Profile"

The endpoint name is:

    profile

URL generation:

    url_for("profile")

## 4. Custom Endpoint Name

We can define a custom endpoint name.

    @app.route("/company", endpoint="company_page")
    def company():
        return "Company"

Generate URL:

    url_for("company_page")

Important:
Use the endpoint name, not necessarily the Python function name.

## 5. Dynamic URL Parameters

We can pass values to url_for().

Example:

    @app.route("/user/<username>")
    def user(username):
        return f"Welcome {username}"

Generate:

    url_for("user", username="Kalid")

Output:

    /user/Kalid

Flask automatically inserts the value into the URL.

## 6. Multiple URL Parameters

Example:

    @app.route("/product/<int:product_id>/<string:name>")
    def product(product_id, name):
        return f"{product_id}: {name}"

Generate:

    url_for("product", product_id=101, name="Laptop")

Output:

    /product/101/Laptop

## 7. Query Parameters

Extra keyword arguments that do not correspond to route
variables are added as query parameters.

Example:

    url_for("search", q="python", page=2)

Output:

    /search?q=python&page=2

## 8. Redirecting Using url_for()

We can combine redirect() and url_for().

    from flask import redirect, url_for

    @app.route("/old-home")
    def old_home():
        return redirect(url_for("home"))

This redirects the user to the home endpoint.

## 9. URL Building in Templates

Flask supports url_for() inside Jinja templates.

Example:

    <a href="{{ url_for('home') }}">Home</a>

    <a href="{{ url_for('about') }}">About</a>

This avoids hardcoding URLs in HTML templates.

## 10. Advantages of url_for()

1. Avoids hardcoded URLs.
2. Makes URL changes easier.
3. Supports dynamic parameters.
4. Helps create maintainable applications.
5. Works with redirects and templates.

## 11. Common Errors

### BuildError

This usually happens when:
- The endpoint name is incorrect.
- A required URL parameter is missing.
- The endpoint is not registered.

Example:

    url_for("unknown_endpoint")

### Missing parameter

If the route requires a parameter:

    @app.route("/user/<username>")
    def user(username):
        return username

You must provide:

    url_for("user", username="Kalid")

## Important Points

- url_for() uses endpoint names.
- Function names are default endpoint names.
- Custom endpoint names can be provided.
- Route parameters can be passed as keyword arguments.
- Extra keyword arguments become query parameters.
