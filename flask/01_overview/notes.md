
# Module 01 - Flask Overview Notes

## 1. What is Flask?

Flask is a lightweight, open-source Python web framework
used to develop web applications and REST APIs.

Flask is classified as a microframework because it provides
the essential web application functionality without forcing
a large built-in architecture.

### Common Uses
- Web applications
- REST APIs
- Backend services
- Microservices
- Machine Learning model APIs

## 2. What is a Web Framework?

A web framework is a collection of tools, libraries and
components that helps developers build web applications.

### Responsibilities
- Handle HTTP requests.
- Generate HTTP responses.
- Manage URL routing.
- Process form data.
- Render HTML templates.
- Connect with databases.
- Manage sessions and cookies.

Examples:
- Flask
- Django
- FastAPI

## 3. Why Flask?

- Easy to learn.
- Lightweight.
- Flexible architecture.
- Python-based.
- Suitable for REST APIs.
- Supports extensions.
- Gives developers architectural control.

## 4. Features of Flask

1. Lightweight framework.
2. Built-in development server.
3. URL routing.
4. Jinja2 template engine.
5. HTTP request handling.
6. Cookie and session support.
7. Error handling.
8. Extension support.
9. Debug mode.
10. REST API development.

## 5. Microframework Concept

Microframework does not mean Flask is only for small
applications.

It means Flask keeps its core functionality minimal.

Additional functionality can be integrated through
extensions and third-party libraries.

Examples:
- Flask-SQLAlchemy
- Flask-Migrate
- Flask-WTF
- Flask-Mail

## 6. Flask Architecture

Basic request-response flow:

Client
  |
  v
HTTP Request
  |
  v
Flask Application
  |
  v
URL Routing
  |
  v
View Function
  |
  v
HTTP Response
  |
  v
Client

## 7. What is WSGI?

WSGI stands for Web Server Gateway Interface.

It is a Python standard interface between a web server
and a Python web application.

Flask is a WSGI application.

Examples of WSGI servers:
- Gunicorn
- uWSGI
- Waitress

## 8. What is Jinja2?

Jinja2 is a template engine used by Flask.

It helps generate dynamic HTML pages.

Example:

<h1>Hello {{ username }}</h1>

The value of username is passed from Python
to the HTML template.

## 9. Flask vs Django vs FastAPI

### Flask
- Lightweight.
- Flexible.
- Minimal built-in components.
- Suitable for web applications and APIs.

### Django
- Full-stack framework.
- Built-in ORM.
- Built-in authentication.
- Admin interface.
- Suitable for feature-rich applications.

### FastAPI
- Modern API framework.
- Type-hint based.
- Automatic API documentation.
- Supports asynchronous endpoints.
- Suitable for API development.

## 10. Flask Use Cases

- REST API development.
- Backend development.
- Microservices.
- Internal tools.
- Machine Learning model serving.
- Lightweight web applications.

## Important Terms

| Term | Meaning |
|---|---|
| Flask | Python web framework |
| Routing | Mapping URLs to functions |
| View Function | Function handling a request |
| WSGI | Web server/application interface |
| Jinja2 | Template engine |
| HTTP | Communication protocol |
| REST API | Resource-based API architecture |
| Extension | Additional Flask functionality |

## Summary

Flask is a lightweight and flexible Python web framework.
It provides essential web development functionality
and allows developers to extend applications as needed.
