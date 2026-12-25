
# Module 03 - Flask Application Notes

## 1. Introduction to Flask Application

A Flask application is a Python application that uses
the Flask framework to handle web requests and generate
responses.

A basic Flask application requires:

1. Import Flask.
2. Create an application instance.
3. Define application behavior.
4. Run the development server.

## 2. Importing Flask

Syntax:

from flask import Flask

Explanation:

- flask: Flask framework package.
- Flask: Main application class.

The Flask class is used to create Flask application instances.

## 3. Understanding Flask Class

Flask is a Python class provided by the Flask framework.

It provides functionality for:

- Request handling.
- URL routing.
- Application configuration.
- Response processing.
- Session management.
- Template rendering.

Example:

from flask import Flask

app = Flask(__name__)

Here, Flask is the class and app is its instance.

## 4. Understanding __name__

__name__ is a special Python variable.

It represents the name of the current Python module.

Possible values:

1. When a Python file runs directly:
   __name__ = "__main__"

2. When imported as a module:
   __name__ = "module_name"

Why use it in Flask?

app = Flask(__name__)

Flask uses the import name to identify application
resources such as templates and static files.

## 5. Creating a Flask Application

Basic syntax:

from flask import Flask

app = Flask(__name__)

This creates a Flask application instance.

Example:

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Flask!"

The route decorator maps the URL to a view function.
We will study routing in Module 04.

## 6. Application Instance

An application instance is an object created
from the Flask class.

Example:

app = Flask(__name__)

Here:

- Flask: Class.
- app: Application instance.
- __name__: Import name.

The application instance manages the application's
configuration and request handling.

## 7. Application Configuration

Flask provides a config object to manage application
settings.

Example:

app.config["DEBUG"] = True
app.config["TESTING"] = False
app.config["SECRET_KEY"] = "development-key"

Common configuration settings:

| Setting | Purpose |
|---|---|
| DEBUG | Enable debug mode |
| TESTING | Enable testing mode |
| SECRET_KEY | Sign session cookies and other security tokens |
| SERVER_NAME | Configure server name information |

Important:
Never use a hardcoded development secret key in production.

## 8. Running Flask Application

Flask provides app.run() to start its development server.

Syntax:

app.run()

Example:

if __name__ == "__main__":
    app.run()

The server starts and listens for incoming requests.

## 9. Development Server

The Flask development server is intended for local
development and testing.

Default address:

http://127.0.0.1:5000/

Default values:

Host: 127.0.0.1
Port: 5000

The development server should not be used as the
production server.

## 10. Debug Mode

Debug mode helps developers identify application errors.

Example:

app.run(debug=True)

Benefits:

- Interactive error pages.
- Automatic code reloading.
- Easier development and debugging.

Security warning:

Never enable the interactive debugger in production.
It can expose sensitive information and allow code execution.

## 11. Host and Port Configuration

Flask development server accepts host and port settings.

Example:

app.run(
    host="127.0.0.1",
    port=5000,
    debug=True
)

Host:

127.0.0.1
Makes the server accessible through local loopback.

0.0.0.0
Binds the server to all available network interfaces.

Port:

5000
Specifies the port on which the server listens.

Example:

app.run(host="0.0.0.0", port=8000)

## 12. Application Lifecycle

Simplified application lifecycle:

1. Import Flask.
2. Create application instance.
3. Load application configuration.
4. Register application routes and extensions.
5. Start the server.
6. Receive HTTP request.
7. Process request.
8. Generate response.
9. Send response to client.

Detailed request lifecycle, including contexts and
middleware, will be covered in later modules.

## 13. __main__ Condition

Example:

if __name__ == "__main__":
    app.run(debug=True)

Explanation:

The condition checks whether the file is being
executed directly.

When imported by another module, the server
does not automatically start.

This makes the application easier to reuse.

## 14. Common Errors

### Error 1: No module named flask

Reason:
Flask is not installed in the active Python environment.

Solution:

python -m pip install Flask

### Error 2: Address already in use

Reason:
Another process is using the same port.

Solution:
Choose another port.

app.run(port=5001)

### Error 3: IndentationError

Reason:
Incorrect Python indentation.

Solution:
Use consistent indentation.

### Error 4: Debugger exposed in production

Reason:
Running the development debugger in a production environment.

Solution:
Use a production WSGI server and disable debug mode.

### Error 5: Wrong Python interpreter

Reason:
The editor is using a different environment.

Solution:
Select the project's virtual environment interpreter.

## 15. Best Practices

1. Use Flask(__name__) to initialize the application.
2. Keep application initialization clear.
3. Use the __main__ condition.
4. Use configuration settings appropriately.
5. Enable debug mode only during development.
6. Do not expose the development debugger publicly.
7. Use a production WSGI server for deployment.
8. Keep secret keys outside source code.

## Summary

A Flask application starts by creating an instance
of the Flask class.

The application instance manages configuration,
request handling and application behavior.

The development server allows developers to test
their applications locally.
