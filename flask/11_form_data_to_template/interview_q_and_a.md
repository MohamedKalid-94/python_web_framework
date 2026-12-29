# Interview Q&A: Form Data to Template

### 1. How do you read form data?
With `request.form`.

### 2. How is data passed to a template?
As keyword arguments to `render_template()`.

### 3. Why is the `name` attribute important?
Fields without it are not sent.

### 4. How do you read multiple checkboxes?
With `request.form.getlist()`.

### 5. Client-side vs server-side validation?
Client-side improves user experience. Server-side is required because
it can't be bypassed by the user.

### 6. What protection is missing from this form?
CSRF protection. Flask-WTF, covered in Module 19, provides it.