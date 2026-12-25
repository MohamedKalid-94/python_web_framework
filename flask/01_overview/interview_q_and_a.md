
# Module 01 - Flask Interview Questions and Answers

## Beginner Questions

### 1. What is Flask?

Flask is a lightweight, open-source Python web framework
used to build web applications and REST APIs.

### 2. Why is Flask called a microframework?

Flask provides essential web development functionality
without including many additional components by default.

Developers can integrate additional functionality
using extensions.

### 3. Is Flask a full-stack framework?

No. Flask is a microframework.

It does not provide all the built-in components
available in full-stack frameworks like Django.

### 4. What are the main features of Flask?

- Lightweight architecture.
- URL routing.
- Jinja2 template engine.
- Request and response handling.
- Session management.
- Extension support.

### 5. What is a web framework?

A web framework provides tools and components
for developing web applications.

It simplifies routing, request handling,
response generation and other common tasks.

## Intermediate Questions

### 6. What is WSGI?

WSGI stands for Web Server Gateway Interface.

It defines the standard interface between
Python web applications and web servers.

### 7. What is Jinja2?

Jinja2 is a template engine used by Flask
to generate dynamic HTML content.

### 8. What is URL routing in Flask?

URL routing maps a requested URL to a
specific Python view function.

### 9. What is the difference between Flask and Django?

Flask is lightweight and flexible.

Django is a full-stack framework with
built-in ORM, authentication and admin functionality.

### 10. Can Flask be used to develop REST APIs?

Yes. Flask supports HTTP routing and response handling,
making it suitable for REST API development.

## Advanced Questions

### 11. Explain the Flask request-response lifecycle.

1. A client sends an HTTP request.
2. The WSGI server passes the request to Flask.
3. Flask creates the request context.
4. URL routing identifies the matching view.
5. The view function processes the request.
6. Flask converts the result into a response.
7. The WSGI server sends the response to the client.

### 12. Is Flask suitable for large applications?

Yes. Flask can support large applications
when designed with proper architecture.

Blueprints, application factories and extensions
help organize complex applications.

### 13. What are Flask extensions?

Extensions add functionality to Flask applications.

Examples:
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-WTF
- Flask-Mail

### 14. What is the difference between Flask and FastAPI?

Flask is a general-purpose lightweight web framework.

FastAPI is designed primarily for modern API development,
with type-hint validation and automatic API documentation.

### 15. Can Flask integrate with Machine Learning models?

Yes. Flask can expose Machine Learning models
through HTTP endpoints and REST APIs.

## Scenario-Based Questions

### 16. When would you choose Flask over Django?

When I need flexibility, a lightweight architecture
or a focused backend API without Django's larger
built-in feature set.

### 17. Can Flask handle multiple routes?

Yes. Flask supports multiple URL routes,
each mapped to appropriate view functions.

### 18. How can Flask applications be extended?

By integrating Flask extensions and Python libraries.

### 19. Can Flask work with SQL databases?

Yes. Flask can integrate with SQLite, PostgreSQL,
MySQL and other databases using suitable libraries.

### 20. How would you use Flask in an AI application?

I can create REST API endpoints using Flask,
load an AI model and return predictions
to frontend applications or other services.

## Interview Preparation Checklist

- [ ] Questions 1-5
- [ ] Questions 6-10
- [ ] Questions 11-15
- [ ] Questions 16-20
- [ ] Explain Flask architecture verbally.
- [ ] Explain a real-world Flask use case.