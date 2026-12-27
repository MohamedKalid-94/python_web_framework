
# Module 11: Form Data to Template – Interview Questions

## Beginner

### 1. How do you create an HTML form in Flask?

**Answer:** Create an HTML form in a Jinja2 template using the HTML `<form>` element, specify its action and method, and define input fields with their `name` attributes.

### 2. How does Flask receive HTML form data?

**Answer:** Flask uses `request.form` to access form fields submitted through form-encoded POST requests.

### 3. What is the purpose of render_template()?

**Answer:** It loads an HTML template from the templates directory, processes it using Jinja2, and returns the rendered HTML response.

### 4. What is the difference between GET and POST?

**Answer:** GET is generally used to retrieve information, while POST is generally used to submit information for processing.

### 5. Why is the name attribute important in HTML form fields?

**Answer:** The browser uses the field's name when submitting the form. Flask uses that name to retrieve the corresponding value.

## Intermediate

### 6. How do you pass Python variables to an HTML template?

**Answer:**

```python
return render_template(
    "profile.html",
    username="Kalid"
)
```

In the template:

```html
<h1>{{ username }}</h1>
```

### 7. How do you retrieve multiple form fields?

**Answer:**

```python
name = request.form.get("name")
email = request.form.get("email")
phone = request.form.get("phone")
```

### 8. What is Jinja2?

**Answer:** Jinja2 is a template engine used by Flask to generate dynamic HTML using Python data, variables, conditions, loops, and template inheritance.

### 9. What happens if a form field is missing?

**Answer:** `request.form.get("field_name")` returns `None` by default. A fallback value can be supplied.

### 10. Why is server-side validation necessary?

**Answer:** Users can bypass browser-side validation. Server-side validation checks submitted data before processing it.

## Advanced

### 11. What is the Post/Redirect/Get pattern?

**Answer:** It is a pattern in which a successful POST request redirects the browser to a GET endpoint. It helps avoid accidental duplicate form submissions when refreshing the result page.

### 12. What is the difference between redirect() and render_template()?

**Answer:**
- `render_template()` renders an HTML template in the current response.
- `redirect()` sends the browser to another URL.

### 13. How do you prevent CSRF attacks in Flask forms?

**Answer:** Use CSRF protection, commonly provided by Flask-WTF, and validate the CSRF token on form submission.

### 14. Is POST data automatically encrypted?

**Answer:** No. POST places data in the request body, but HTTPS is needed to encrypt information in transit.

### 15. How can you display form data safely in Jinja2?

**Answer:** Keep Jinja2 autoescaping enabled for HTML templates and avoid marking untrusted user input as safe HTML.
