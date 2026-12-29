
# Flask Extensions – Notes

## 1. What are Flask extensions?

Flask extensions are additional Python packages that add functionality to Flask applications.

Flask provides the core web framework. Extensions help developers add features without implementing everything from scratch.

Examples:

- Database management
- User authentication
- Form validation
- Email functionality
- Database migrations
- Cross-origin API access

## 2. Why do we need extensions?

Imagine building a job portal.

Without extensions, you may need to implement:

- Database connection management
- User authentication
- Password login workflows
- Form validation
- Database schema changes
- Email delivery

Extensions provide reusable implementations for these common requirements.

## 3. Installing Flask extensions

Use pip:

```powershell
pip install Flask-SQLAlchemy
pip install Flask-WTF
pip install Flask-Login
pip install Flask-Migrate
pip install Flask-Mail
pip install Flask-CORS
```

## 4. Flask-SQLAlchemy

Flask-SQLAlchemy integrates SQLAlchemy with Flask.

It helps applications:

- Connect to databases
- Define models
- Insert records
- Query records
- Update records
- Delete records

Example:

```python
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
```

Initialize it:

```python
db.init_app(app)
```

Example model:

```python
class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(80),
        unique=True,
        nullable=False
    )
```

## 5. Flask-WTF

Flask-WTF integrates WTForms with Flask.

It provides:

- Form classes
- Input validation
- CSRF protection
- Form processing

Example:

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):

    username = StringField(
        "Username",
        validators=[DataRequired()]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired()]
    )

    submit = SubmitField("Login")
```

## 6. Flask-Login

Flask-Login helps manage user authentication sessions.

It provides:

- Login management
- Logout management
- Current user information
- Login-required route protection
- Remember-me functionality

Example:

```python
from flask_login import LoginManager

login_manager = LoginManager()

login_manager.init_app(app)

login_manager.login_view = "login"
```

A user model normally implements Flask-Login's `UserMixin`.

```python
from flask_login import UserMixin

class User(UserMixin, db.Model):
    ...
```

## 7. Flask-Migrate

Flask-Migrate integrates Alembic database migrations with Flask-SQLAlchemy.

It helps manage database schema changes.

Install:

```powershell
pip install Flask-Migrate
```

Initialize:

```python
from flask_migrate import Migrate

migrate = Migrate()

migrate.init_app(app, db)
```

Common commands:

```powershell
flask --app practice db init
flask --app practice db migrate -m "Create user table"
flask --app practice db upgrade
```

## 8. Flask-Mail

Flask-Mail integrates email sending into Flask.

Example:

```python
from flask_mail import Mail, Message

mail = Mail()
mail.init_app(app)
```

Send an email:

```python
message = Message(
    subject="Welcome",
    recipients=["user@example.com"],
    body="Welcome to ITJobRadar"
)

mail.send(message)
```

SMTP configuration is required. Do not hardcode email passwords or credentials in source code.

## 9. Flask-CORS

Flask-CORS enables Cross-Origin Resource Sharing.

Browsers restrict certain cross-origin requests. CORS lets a server specify which origins may access its resources through browser-based cross-origin requests.

Example:

```python
from flask_cors import CORS

CORS(app)
```

For production, configure only the trusted origins that need access.

## 10. What is init_app()?

Many Flask extensions support creating an extension object separately from an application instance.

Example:

```python
db = SQLAlchemy()

def create_app():

    app = Flask(__name__)

    db.init_app(app)

    return app
```

This makes it easier to reuse an extension across different Flask application instances.

## 11. Application factory pattern

An application factory is a function that creates and configures a Flask application.

Example:

```python
def create_app():

    app = Flask(__name__)

    app.config["SECRET_KEY"] = "development-key"

    db.init_app(app)

    return app
```

Benefits:

- Better project organization
- Easier testing
- Multiple application configurations
- Reusable extension objects
- Easier scaling of larger applications

## 12. Extension comparison

| Extension | Purpose |
|---|---|
| Flask-SQLAlchemy | Database integration |
| Flask-WTF | Forms and CSRF protection |
| Flask-Login | User authentication session management |
| Flask-Migrate | Database migrations |
| Flask-Mail | Email sending |
| Flask-CORS | Cross-origin resource sharing |

## 13. Important security practices

1. Use password hashing.
2. Keep secret keys in environment variables.
3. Enable CSRF protection for browser forms.
4. Use trusted CORS origins.
5. Protect authenticated routes.
6. Keep database credentials secure.
7. Use HTTPS in production.
8. Never expose SMTP credentials.
9. Use migrations to manage database schema changes.
10. Validate user input on the server.
