# Interview Q&A: Static Files

### 1. What are static files?
Files served as they are, such as CSS, JavaScript and images.

### 2. Where does Flask look for them?
In the `static/` folder, served at `/static/`.

### 3. Why use `url_for()` for them?
The links stay correct if the app's URL prefix or static path changes.

### 4. Static vs template files?
Templates are processed by Jinja2 on the server. Static files are not.

### 5. How are static files served in production?
Usually by a web server such as Nginx or a CDN, which is more efficient.