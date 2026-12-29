# Notes: Cookies

A cookie is a small piece of data stored by the browser and sent back
with later requests.

| Task | Code |
|---|---|
| Set | `response.set_cookie()` |
| Read | `request.cookies.get()` |
| Delete | `response.delete_cookie()` |

| Option | Purpose |
|---|---|
| max_age | Lifetime in seconds |
| httponly | Hides it from JavaScript |
| secure | Sent only over HTTPS |
| samesite | Controls cross-site sending |

Users can read and edit cookies. Never store passwords or roles in them.