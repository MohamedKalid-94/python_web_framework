# Notes: HTTP Methods

| Method | Purpose |
|---|---|
| GET | Read data |
| POST | Create or submit data |
| PUT | Replace data |
| PATCH | Update part of data |
| DELETE | Remove data |

## Reading input
| Source | Flask |
|---|---|
| Query string | `request.args` |
| Form | `request.form` |
| JSON body | `request.get_json()` |

`@app.get`, `@app.post` and `@app.delete` are shortcuts for
`@app.route(..., methods=[...])`.