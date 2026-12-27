
# Flask Message Flashing – Notes

## 1. What are flash messages?

Flash messages are temporary messages used to communicate the result of an action to the user.

Examples:

- Login successful.
- Registration completed.
- Invalid credentials.
- Job application submitted.
- Record deleted successfully.

Flash messages are commonly displayed after a redirect.

## 2. Why do we need flash messages?

Without flash messages, users may not know whether an action was successful or failed.

Flash messages provide feedback without requiring a separate permanent notification system.

## 3. Import flash

```python
from flask import Flask, flash

app = Flask(__name__)

app.secret_key = "development-secret-key"
```

Flask requires a configured secret key because its default flash message storage uses the session mechanism.

## 4. Creating a flash message

Use `flash()`.

```python
@app.route("/success")
def success():

    flash("Operation completed successfully!")

    return "Message created"
```

The message is stored for retrieval by a subsequent request.

## 5. Reading flash messages

Use `get_flashed_messages()`.

```python
from flask import get_flashed_messages
```

Example:

```python
@app.route("/messages")
def messages():

    messages = get_flashed_messages()

    return {
        "messages": messages
    }
```

By default, retrieving messages consumes them from the session.

## 6. Displaying flash messages in HTML

```html
{% with messages = get_flashed_messages() %}

    {% for message in messages %}

        <p>{{ message }}</p>

    {% endfor %}

{% endwith %}
```

Explanation:

- `get_flashed_messages()` retrieves pending messages.
- `{% for %}` loops through messages.
- `{{ message }}` displays the message.
- `{% with %}` creates a local template variable scope.

## 7. Flash message categories

Flask supports categories to distinguish message types.

```python
flash("Login successful!", "success")

flash("Invalid credentials!", "error")

flash("Please complete your profile.", "warning")

flash("Welcome to ITJobRadar!", "info")
```

Common categories:

| Category | Purpose |
|---|---|
| success | Successful operation |
| error | Error notification |
| warning | Warning notification |
| info | General information |
| message | Default category |

## 8. Retrieve messages with categories

```python
messages = get_flashed_messages(
    with_categories=True
)
```

The result contains category-message pairs.

Example:

```python
[
    ("success", "Login successful!"),
    ("warning", "Complete your profile.")
]
```

## 9. Display categories in Jinja2

```html
{% with messages = get_flashed_messages(with_categories=true) %}

    {% for category, message in messages %}

        <div class="alert alert-{{ category }}">
            {{ message }}
        </div>

    {% endfor %}

{% endwith %}
```

The category can be used to apply different CSS styles.

## 10. Filtering flash messages by category

```python
get_flashed_messages(
    category_filter=["success"]
)
```

This retrieves only messages belonging to the specified categories.

Example:

```python
get_flashed_messages(
    with_categories=True,
    category_filter=["success", "error"]
)
```

## 11. Flash message with redirect

This is a common real-world pattern.

```python
from flask import flash, redirect, url_for

@app.route("/register", methods=["POST"])
def register():

    # Registration processing

    flash(
        "Registration completed successfully!",
        "success"
    )

    return redirect(url_for("home"))
```

The redirected page retrieves and displays the message.

## 12. Flash message lifecycle

1. A user submits a form.
2. Flask processes the request.
3. Flask calls `flash()`.
4. The message is stored in the session.
5. Flask redirects the browser.
6. The next request calls `get_flashed_messages()`.
7. The template displays the message.
8. The retrieved message is removed from the pending message list.

Important: Flash messages are designed for small amounts of temporary data. Large messages may exceed practical cookie-size limits with Flask's default session implementation.

## 13. Flash messages vs regular session values

| Flash messages | Session values |
|---|---|
| Intended for temporary notifications | Intended for information maintained across requests |
| Retrieved using get_flashed_messages() | Retrieved using session |
| Normally consumed when retrieved | Remain until changed, removed, or session expires |
| Commonly used after redirects | Commonly used for login state and preferences |

## 14. Important security practices

- Never flash passwords or secret tokens.
- Keep Jinja2 autoescaping enabled.
- Use meaningful categories.
- Keep messages short and clear.
- Avoid exposing sensitive technical details in error messages.
- Configure a strong secret key.
