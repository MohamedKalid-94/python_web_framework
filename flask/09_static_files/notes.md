# Notes: Static Files

Static files are sent to the browser unchanged: CSS, JavaScript, images
and fonts.

| Item | Detail |
|---|---|
| Default folder | `static/` |
| URL path | `/static/...` |
| Build the link | `url_for('static', filename='css/style.css')` |

## Browser caching
If a change does not appear, hard refresh with `Ctrl + F5`.

Everything in `static/` is public. Never put secrets there.