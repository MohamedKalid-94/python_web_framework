# Notes: Message Flashing

| Task | Code |
|---|---|
| Send | `flash("Saved", "success")` |
| Read | `get_flashed_messages()` |
| With categories | `get_flashed_messages(with_categories=true)` |

- A message is stored in the session until it is read.
- Flashing needs a `SECRET_KEY`.
- Put the display code in the base template.