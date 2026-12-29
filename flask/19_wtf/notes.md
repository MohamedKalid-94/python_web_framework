# Notes: Flask-WTF

| Item | Purpose |
|---|---|
| `FlaskForm` | Base class for forms |
| Field | One input, such as `StringField` |
| Validator | Rule for a field |
| `validate_on_submit()` | Submitted and valid |
| `csrf_token` | Proves the form came from your site |

`novalidate` turns off browser checks so you can see server errors.
Remove it in real apps if you want both.