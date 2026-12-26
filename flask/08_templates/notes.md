
# Flask Templates – Notes

## 1. What are Templates?

Templates are HTML files that define the presentation
of a web page.

Flask uses templates to separate frontend HTML from
backend Python code.

Example:

    Python Backend -> HTML Template -> Browser

## 2. What is Jinja2?

Jinja2 is the template engine used by Flask.

It allows us to insert dynamic values, conditions,
loops and reusable template structures into HTML.

## 3. Template Directory

Flask looks for templates inside a folder named templates.

Example:

    project/
    |
    |-- practice.py
    |
    |-- templates/
        |-- index.html
        |-- about.html

## 4. render_template()

Flask provides render_template() to load and render
an HTML template.

Import:

    from flask import render_template

Example:

    @app.route("/")
    def home():
        return render_template("index.html")

## 5. Passing Variables

We can pass Python variables into templates.

Python:

    @app.route("/profile")
    def profile():
        return render_template(
            "profile.html",
            username="Kalid",
            role="Senior Developer"
        )

HTML:

    <h1>Welcome {{ username }}</h1>
    <p>Role: {{ role }}</p>

## 6. Jinja2 Variable Syntax

Use double curly braces to display values.

    {{ username }}
    {{ role }}
    {{ employee.name }}

## 7. Jinja2 If Conditions

Use {% if %} for conditional rendering.

    {% if age >= 18 %}
        <p>Adult</p>
    {% else %}
        <p>Minor</p>
    {% endif %}

## 8. Jinja2 For Loops

Use {% for %} to iterate over collections.

    {% for user in users %}
        <p>{{ user.name }}</p>
    {% endfor %}

## 9. Jinja2 Filters

Filters transform values before displaying them.

Examples:

    {{ username | upper }}
    {{ username | lower }}
    {{ name | title }}
    {{ message | default("No message") }}

Common filters:

| Filter | Purpose |
|--------|---------|
| upper | Converts to uppercase |
| lower | Converts to lowercase |
| title | Converts to title case |
| length | Returns length |
| default | Supplies a default value |
| replace | Replaces text |
| join | Joins collection items |

## 10. Template Inheritance

Template inheritance allows multiple HTML pages
to reuse a common layout.

base.html:

    <html>
    <body>
        <header>My Website</header>

        {% block content %}
        {% endblock %}

        <footer>Copyright</footer>
    </body>
    </html>

child template:

    {% extends "base.html" %}

    {% block content %}
        <h1>Home Page</h1>
    {% endblock %}

## 11. Important Jinja2 Syntax

| Syntax | Purpose |
|--------|---------|
| {{ value }} | Display a value |
| {% if %} | Conditional logic |
| {% for %} | Loop |
| {% endif %} | End condition |
| {% endfor %} | End loop |
| {% extends %} | Inherit another template |
| {% block %} | Define a replaceable section |
| {# comment #} | Template comment |

## 12. Important Points

- Flask uses Jinja2 as its template engine.
- render_template() loads HTML templates.
- Templates are normally stored in the templates folder.
- Python values can be passed as keyword arguments.
- Jinja2 supports loops, conditions and filters.
- Template inheritance avoids repeated HTML.
