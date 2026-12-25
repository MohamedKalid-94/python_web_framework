
# Flask Variable Rules – Notes

## 1. What are Variable Rules?

Variable rules allow us to create dynamic URLs.

Instead of creating separate routes for every user,
product, or student, we can capture values from the URL.

Example:

    @app.route("/user/<username>")
    def user_profile(username):
        return f"Welcome {username}"

URLs:

    /user/Kalid
    /user/John
    /user/Ravi

The same function handles all three URLs.

## 2. String Converter

The string converter is the default converter.

    @app.route("/user/<username>")
    def user_profile(username):
        return f"User: {username}"

It captures one path segment as a string.
It does not capture a slash.

Explicit syntax:

    @app.route("/user/<string:username>")

## 3. Integer Converter

The integer converter accepts integer values.

    @app.route("/student/<int:student_id>")
    def student(student_id):
        return f"Student ID: {student_id}"

Example:

    /student/101

Here, student_id is an integer.

A URL such as /student/abc does not match this route.

## 4. Float Converter

The float converter accepts floating-point values.

    @app.route("/price/<float:amount>")
    def price(amount):
        return f"Price: {amount}"

Example:

    /price/499.50

## 5. Path Converter

The path converter captures a complete path, including slashes.

    @app.route("/files/<path:filename>")
    def files(filename):
        return f"File path: {filename}"

Example:

    /files/docs/python/notes

Captured value:

    docs/python/notes

## 6. Multiple URL Parameters

We can capture more than one value in a route.

    @app.route("/product/<int:product_id>/<string:name>")
    def product(product_id, name):
        return f"Product ID: {product_id}, Name: {name}"

Example:

    /product/101/laptop

The captured values are passed as function arguments.

## 7. Common Flask URL Converters

| Converter | Purpose |
|-----------|---------|
| string | Captures one path segment |
| int | Captures an integer |
| float | Captures a floating-point number |
| path | Captures a path including slashes |
| uuid | Captures a UUID value |
| any | Matches one value from a specified list |

## 8. Any Converter

The any converter matches one of the specified values.

    @app.route("/category/<any(software,testing,data):category>")
    def category(category):
        return f"Category: {category}"

Valid examples:

    /category/software
    /category/testing
    /category/data

Other category values do not match.

## 9. Important Points

- URL parameters make routes dynamic.
- Captured values are passed to route functions.
- Converter types validate and convert URL values.
- Route parameter names must match function parameter names.
- Invalid converter values generally result in a 404 response.
