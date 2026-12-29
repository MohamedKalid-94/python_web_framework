# Notes: Sessions

A session stores data for one user across requests. By default Flask
keeps it in a signed cookie in the browser.

| Task | Code |
|---|---|
| Store | `session["key"] = value` |
| Read | `session.get("key")` |
| Remove one | `session.pop("key", None)` |
| Remove all | `session.clear()` |

- Signed means changes are detected.
- Signed is not encrypted: users can read the contents.
- Never store passwords or secrets in the session.