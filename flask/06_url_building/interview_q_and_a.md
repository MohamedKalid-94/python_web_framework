# Interview Q&A: URL Building

### 1. What does `url_for()` do?
It builds a URL from an endpoint name and its values.

### 2. Why is it better than hardcoding?
Routes can change in one place, and special characters are encoded for
you.

### 3. What happens to unknown arguments?
They become query parameters.

### 4. What does `redirect()` return?
A response with a redirect status, 302 by default.

### 5. What is `test_request_context()`?
It simulates a request so request-dependent functions work in scripts
and tests.