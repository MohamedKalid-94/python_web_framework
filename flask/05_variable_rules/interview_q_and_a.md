# Interview Q&A: Variable Rules

### 1. What are variable rules?
URL parts marked with `<name>` that are passed to the view function.

### 2. Which converters are built in?
string, int, float, path, uuid and any.

### 3. What happens if the type doesn't match?
The rule doesn't match, so Flask returns 404 unless another rule does.

### 4. string vs path?
string rejects slashes; path accepts them.

### 5. Why use `escape()`?
To stop user input from running as HTML or script (XSS).