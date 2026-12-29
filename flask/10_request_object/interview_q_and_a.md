# Interview Q&A: Request Object

### 1. What is the request object?
An object holding the data of the incoming HTTP request.

### 2. `args` vs `form`?
`args` reads the query string. `form` reads form data from the body.

### 3. Why prefer `.get()`?
It returns a default instead of failing on a missing key.

### 4. What does `get_json(silent=True)` do?
It returns None instead of raising an error when the JSON can't be read.

### 5. How can `request` be global but safe?
It is a context-local proxy, so each request sees only its own data.

### 6. Can you trust request data?
No. Clients can send anything, including headers.