# Notes: Flask Application

The application object is the centre of a Flask project. It holds the
routes and settings.

## app.run() parameters
| Parameter | Default | Meaning |
|---|---|---|
| host | 127.0.0.1 | Address to listen on |
| port | 5000 | Port number |
| debug | False | Auto reload and error debugger |

## Two ways to add a route
| Way | When to use |
|---|---|
| `@app.route()` | Most cases |
| `app.add_url_rule()` | When registering routes from code |

## Important
`host="0.0.0.0"` makes the app reachable from your network. Never
combine it with `debug=True`.