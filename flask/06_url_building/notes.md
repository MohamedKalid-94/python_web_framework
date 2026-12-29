# Notes: URL Building

`url_for(endpoint, **values)` builds a URL for a route.

| Argument | Result |
|---|---|
| Matches a URL variable | Placed in the path |
| Extra argument | Added as a query string |
| `_external=True` | Full URL with host |

## Why not hardcode URLs?
If a route changes, `url_for()` updates every link automatically.

## Static files
`url_for("static", filename="style.css")` gives `/static/style.css`.