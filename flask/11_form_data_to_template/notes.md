
# Module 11: Form Data to Template – Notes

## 1. What is an HTML form?

An HTML form collects information from users.

Examples:

- Login form
- Registration form
- Job application form
- Contact form
- Feedback form

Example:

```html
<form action="/submit" method="POST">

    <input type="text" name="username">

    <input type="email" name="email">

    <button type="submit">Submit</button>

</form>
```

## 2. Form attributes

### action

Specifies the URL where the form data is submitted.

```html
<form action="/submit">
```

### method

Specifies how the browser sends the data.

Common methods:

- GET
- POST

### name

The `name` attribute identifies each form field when the browser submits it.

Example:

```html
<input type="text" name="username">
```

Flask retrieves it using:

```python
username = request.form.get("username")
```

## 3. GET vs POST

| GET | POST |
|---|---|
| Data is usually sent in URL query parameters | Data is sent in the request body |
| Suitable for searches and filters | Suitable for form submissions |
| Can be bookmarked with its query string | Request body is not part of the URL |
| Not suitable for sensitive data | Does not itself make data secure |

Important: POST does not encrypt data. Use HTTPS to protect information in transit.

## 4. Import required functions

```python
from flask import Flask, render_template, request
```

- Flask: creates the application.
- render_template: loads an HTML template.
- request: accesses incoming request data.

## 5. Reading form data

```python
@app.route("/submit", methods=["POST"])
def submit():

    username = request.form.get("username")
    email = request.form.get("email")

    return {
        "username": username,
        "email": email
    }
```

## 6. Passing data to a template

Flask:

```python
@app.route("/profile")
def profile():

    username = "Kalid"

    return render_template(
        "profile.html",
        username=username
    )
```

Jinja2:

```html
<h1>Welcome {{ username }}</h1>
```

`{{ }}` displays a variable in a template.

## 7. Displaying submitted form data

Flask:

```python
@app.route("/submit", methods=["POST"])
def submit():

    username = request.form.get("username")

    return render_template(
        "success.html",
        username=username
    )
```

Template:

```html
<h1>Application Submitted</h1>

<p>Welcome {{ username }}</p>
```

## 8. Basic form validation

```python
@app.route("/register", methods=["POST"])
def register():

    username = request.form.get("username", "").strip()

    if not username:
        return "Username is required", 400

    return f"Welcome {username}"
```

Validation should happen on the server even when HTML fields use `required`.

## 9. Handling multiple form fields

```python
@app.route("/apply", methods=["POST"])
def apply():

    name = request.form.get("name")
    email = request.form.get("email")
    skills = request.form.get("skills")

    return render_template(
        "success.html",
        name=name,
        email=email,
        skills=skills
    )
```

## 10. Redirect after submission

A common pattern is Post/Redirect/Get (PRG).

```python
from flask import redirect, url_for

@app.route("/submit", methods=["POST"])
def submit():

    # Process form data here

    return redirect(url_for("success"))
```

This helps prevent accidental form resubmission when a user refreshes the success page.

## 11. Important concepts

| Concept | Purpose |
|---|---|
| form | Collects user information |
| action | Submission destination |
| method | HTTP method |
| name | Identifies a form field |
| request.form | Reads submitted form fields |
| render_template | Renders an HTML template |
| {{ variable }} | Displays a variable |
| redirect | Redirects the browser |
| url_for | Builds a URL for a Flask endpoint |

## 12. Important security notes

- Validate all submitted data on the server.
- Never trust browser-side validation alone.
- Use HTTPS in production.
- Never display or log passwords.
- Keep Jinja2 autoescaping enabled for normal HTML templates.
- Use CSRF protection for production forms, commonly with Flask-WTF.
