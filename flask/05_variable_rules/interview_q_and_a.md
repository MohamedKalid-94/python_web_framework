
# Module 05 – Flask Variable Rules Interview Questions

## Beginner Level

### 1. What are variable rules in Flask?

Variable rules allow us to capture dynamic values from
URLs and pass them to route functions.

### 2. Why do we use dynamic URLs?

They allow one route to handle multiple values instead
of creating separate routes for every record.

### 3. What is the default URL converter?

The default converter is string.

### 4. What does the int converter do?

It captures an integer value from a URL and passes it
to the route function as an integer.

### 5. What does the path converter do?

It captures a complete path, including slashes.

## Intermediate Level

### 6. What is the difference between string and path converters?

The string converter captures one path segment.
The path converter can capture multiple segments separated
by slashes.

### 7. Can we use multiple parameters in one route?

Yes.

    @app.route("/product/<int:id>/<string:name>")
    def product(id, name):
        return f"{id}: {name}"

### 8. What happens if an integer converter receives text?

The URL does not match the route and Flask normally returns
a 404 Not Found response.

### 9. What is the any converter?

It matches one value from a predefined set of values.

### 10. What is a UUID converter?

It captures a UUID-formatted value and passes it to the
route function as a UUID object.

## Practical Interview Task

Create a Flask application with:

1. User profile route
2. Employee ID route
3. Product price route
4. Document path route
5. Course details route

Use the appropriate URL converters for each route.
