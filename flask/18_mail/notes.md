# Notes: Flask-Mail

| Item | Meaning |
|---|---|
| SMTP | Protocol for sending email |
| TLS | Encrypts the connection |
| `Mail(app)` | Connects the extension |
| `Message` | Subject, recipients and body |
| `mail.send()` | Sends the message |
| `MAIL_SUPPRESS_SEND` | Skips actual sending |

`mail.send()` blocks the request. Larger apps use a task queue such as
Celery.