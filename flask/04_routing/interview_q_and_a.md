# Interview Q&A: Routing

### 1. What is routing?
Matching a request URL to the function that handles it.

### 2. Can one function have several URLs?
Yes, by stacking `@app.route` decorators.

### 3. What is an endpoint?
The name Flask uses to identify a route. It defaults to the function
name.

### 4. How does the trailing slash matter?
A rule ending in a slash redirects requests that omit it. A rule
without one returns 404 when the slash is added.

### 5. 404 vs 405?
404 means no matching URL. 405 means the method is not allowed.

### 6. Which methods does a route accept by default?
GET, plus HEAD and OPTIONS added automatically.