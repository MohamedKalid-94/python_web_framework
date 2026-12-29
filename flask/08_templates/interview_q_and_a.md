# Interview Q&A: Templates

### 1. What is Jinja2?
The template engine Flask uses to generate HTML.

### 2. What does `render_template()` do?
It loads a template, fills in the variables and returns the result.

### 3. What is template inheritance?
Child templates reuse a base layout and override its blocks.

### 4. `{{ }}` vs `{% %}`?
The first prints a value. The second runs logic.

### 5. What is autoescaping?
Special characters are converted so user input shows as text instead of
running as HTML.

### 6. What does the `safe` filter do?
It turns escaping off for a value. Never use it on untrusted input.