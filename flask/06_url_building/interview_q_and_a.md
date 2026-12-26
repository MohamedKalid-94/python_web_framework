
# Module 06 – Flask URL Building Interview Questions

## Beginner Level

### 1. What is URL building in Flask?

URL building is the process of generating URLs dynamically
using endpoint names instead of hardcoding URL strings.

### 2. What is url_for()?

url_for() is a Flask function that generates a URL for
a registered endpoint.

### 3. What is an endpoint?

An endpoint is the internal name used to identify a route.
By default, it is the view function name.

### 4. How do you generate a URL for a route?

    url_for("home")

### 5. Can url_for() accept parameters?

Yes. It accepts keyword arguments for dynamic route values.

    url_for("user", username="Kalid")

## Intermediate Level

### 6. What happens when extra keyword arguments are passed?

Arguments that do not correspond to route variables are
generally added as query parameters.

### 7. How do you generate a URL for a custom endpoint?

    url_for("company_page")

### 8. Why is url_for() better than hardcoding URLs?

It improves maintainability because URLs can change without
requiring every reference to be updated manually.

### 9. How do you redirect using url_for()?

    return redirect(url_for("home"))

### 10. Can url_for() be used inside HTML templates?

Yes. Flask supports url_for() inside Jinja templates.

    <a href="{{ url_for('home') }}">Home</a>

## Practical Interview Task

Create a Flask application with:

1. Home route
2. Employee route with dynamic employee ID
3. Product route with multiple parameters
4. Search route with query parameters
5. Dashboard route with a custom endpoint
6. Redirect from an old URL to the dashboard

Use url_for() to generate all required URLs.
