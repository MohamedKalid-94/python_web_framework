
# Module 09 – Flask Static Files Interview Questions

## Beginner Level

### 1. What are static files in Flask?

Static files are resources such as CSS, JavaScript,
images and fonts that are served separately from templates.

### 2. Where should static files be stored?

By default, Flask looks for static files inside a folder
named static.

### 3. How do you connect CSS to a Flask template?

    <link rel="stylesheet"
          href="{{ url_for('static', filename='css/style.css') }}">

### 4. How do you connect JavaScript?

    <script src="{{ url_for('static', filename='js/script.js') }}"></script>

### 5. How do you display an image?

    <img src="{{ url_for('static', filename='images/logo.png') }}"
         alt="Logo">

## Intermediate Level

### 6. What is url_for('static')?

It generates the URL for a file stored in Flask's static folder.

### 7. Why should we use url_for() for static files?

It avoids hardcoded asset URLs and generates the correct URL
based on Flask's static URL configuration.

### 8. Can Flask use a custom static folder?

Yes.

    app = Flask(__name__, static_folder="assets")

### 9. What is the difference between templates and static files?

Templates contain dynamic HTML rendered by Jinja2.
Static files are resources such as CSS, JavaScript and images.

### 10. Why might CSS fail to load?

Possible reasons include incorrect file paths, missing files,
incorrect template references or browser caching.

### 11. What is static file caching?

It allows browsers to reuse previously downloaded assets
instead of downloading them on every request.

## Practical Interview Task

Create a Flask application with:

1. A home page.
2. An external CSS file.
3. An external JavaScript file.
4. A logo image.
5. A gallery page.
6. Static URLs generated using url_for().
