# Notes: Flask Overview

## Web framework
A set of ready-made tools for building web applications, so you don't
handle low-level networking yourself.

## Flask
A Python "microframework". The core is small, and you add extensions
for things like databases and login.

## Key parts
| Term | Meaning |
|---|---|
| WSGI | Standard way a Python web server talks to a Python app |
| Werkzeug | Library that handles requests, responses and routing |
| Jinja2 | Template engine that builds HTML pages |
| Route | A URL mapped to a function |
| View function | The function that returns the response |

## Request flow
Browser -> Server -> Flask finds the route -> Function runs -> Response