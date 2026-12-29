# Notes: Request Object

`request` holds the data of the current HTTP request.

| Attribute | Contains |
|---|---|
| `method` | GET, POST and so on |
| `path` | URL path |
| `args` | Query string |
| `form` | Form fields |
| `get_json()` | JSON body |
| `headers` | HTTP headers |
| `cookies` | Cookies sent by the client |
| `files` | Uploaded files |

Use `.get()` to avoid an error when a key is missing. Always validate
client data.