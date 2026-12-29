# Notes: Routing

| Term | Meaning |
|---|---|
| Route | URL rule linked to a function |
| Endpoint | Internal name of a route, by default the function name |
| url_map | Table of all registered rules |

## Trailing slash
| Rule | Visit without slash | Visit with slash |
|---|---|---|
| `/projects/` | Redirects | Works |
| `/about` | Works | 404 |

## Status codes
- 404: no rule matches the URL.
- 405: the URL exists, but the HTTP method is not allowed.