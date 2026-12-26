
# Module 08 – Flask Templates Interview Questions

## Beginner Level

### 1. What are templates in Flask?

Templates are HTML files used to define the presentation
of web pages. Flask renders them using Jinja2.

### 2. What is Jinja2?

Jinja2 is the template engine used by Flask.
It supports dynamic variables, loops, conditions and filters.

### 3. What is render_template()?

render_template() loads an HTML template from the templates
directory and returns the rendered result.

### 4. Where should Flask templates be stored?

By default, Flask looks for HTML templates inside
a folder named templates.

### 5. How do you pass data to a template?

    return render_template(
        "profile.html",
        username="Kalid"
    )

In HTML:

    {{ username }}

## Intermediate Level

### 6. What is the difference between {{ }} and {% %}?

{{ }} displays values.
{% %} contains template statements such as loops and conditions.

### 7. How do you write a loop in Jinja2?

    {% for user in users %}
        {{ user.name }}
    {% endfor %}

### 8. How do you write conditions in Jinja2?

    {% if age >= 18 %}
        Adult
    {% else %}
        Minor
    {% endif %}

### 9. What is template inheritance?

Template inheritance allows multiple templates to reuse
a common parent layout.

### 10. What is the purpose of {% block %}?

It defines a section in a parent template that child templates
can override.

### 11. What are Jinja2 filters?

Filters transform values before displaying them.

Example:

    {{ username | upper }}

### 12. Why should we use templates instead of returning HTML
directly from Python functions?

Templates separate presentation from backend logic,
making applications easier to maintain.

## Practical Interview Task

Build a Flask application with:

1. Home page
2. Employee profile page
3. Employee list page
4. Dashboard
5. Base template shared across all pages

Use Jinja2 variables, loops, conditions and inheritance.
