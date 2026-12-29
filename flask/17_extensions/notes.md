# Notes: Extensions

An extension is a package that adds a feature to Flask.

| Extension | Purpose |
|---|---|
| Flask-CORS | Cross-origin requests |
| Flask-SQLAlchemy | Database ORM |
| Flask-WTF | Forms and CSRF protection |
| Flask-Mail | Sending email |
| Flask-Login | User sessions for login |

## Usual patterns
- `ext = Extension(app)`
- `ext = Extension()` followed by `ext.init_app(app)`

CORS is enforced by browsers. It is not authentication.