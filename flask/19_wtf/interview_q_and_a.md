# Interview Q&A: Flask-WTF

### 1. What is CSRF?
An attack that makes a logged-in user's browser send an unwanted
request.

### 2. How does a CSRF token help?
The server rejects forms without a valid token, which another site
cannot normally read.

### 3. What does `validate_on_submit()` check?
That the request is a submission, such as POST, and the data is valid.

### 4. Why define forms as classes?
Fields and rules stay in one reusable place.

### 5. How do you write a custom validator?
Add a method named `validate_<fieldname>` that raises `ValidationError`.