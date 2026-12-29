# Notes: Templates

| Syntax | Purpose |
|---|---|
| `{{ value }}` | Print a value |
| `{% ... %}` | Logic such as if and for |
| `{# ... #}` | Comment |
| `value \| filter` | Transform a value |
| `{% extends %}` | Reuse a base layout |
| `{% block %}` | Section a child page fills |

- Flask looks for files in the `templates/` folder.
- HTML templates escape values automatically.
- Keep calculations in Python and display in the template.