# Notes: Deployment

| Term | Meaning |
|---|---|
| WSGI server | Runs the app for real traffic |
| Worker | A process that handles requests |
| Reverse proxy | Sits in front, such as Nginx |
| Container | App packaged with its dependencies |
| Health check | URL that reports the app is alive |

`app:app` means file `app.py`, object `app`.

## Before going live
- Debug off.
- Secrets in environment variables.
- HTTPS enabled.
- Tests passing.
- Logs collected.
- Database backed up.