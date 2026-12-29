# Notes: Redirect and Errors

| Code | Meaning |
|---|---|
| 301 | Moved permanently |
| 302 | Found, temporary (default) |
| 303 | See other, follow with GET |
| 307 | Temporary, keeps the method |
| 400 | Bad request |
| 401 | Not authenticated |
| 403 | Not allowed |
| 404 | Not found |
| 500 | Server error |

- `redirect()` sends the client to another URL.
- `abort()` stops the request with an error.
- `@app.errorhandler` customises the error response.

Browsers may cache 301, so use 302 while testing.