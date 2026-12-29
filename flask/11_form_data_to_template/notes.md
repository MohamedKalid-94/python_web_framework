# Notes: Form Data to Template

## Flow
Form -> POST -> request.form -> render_template() -> HTML result

| Item | Purpose |
|---|---|
| `name` attribute | Key used in `request.form` |
| `action` | URL that receives the form |
| `method` | GET or POST |
| `getlist()` | All values for one key |

Browser checks such as `required` can be bypassed, so validate on the
server too.