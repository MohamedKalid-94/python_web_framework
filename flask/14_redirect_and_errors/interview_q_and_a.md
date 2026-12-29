# Interview Q&A: Redirect and Errors

### 1. 301 vs 302?
301 is permanent and may be cached. 302 is temporary.

### 2. 401 vs 403?
401 means you are not authenticated. 403 means you are refused access.

### 3. What does `abort()` do?
It raises an HTTP exception that ends the request.

### 4. Why use custom error pages?
They are friendlier and avoid exposing internal details.

### 5. What is an open redirect?
Redirecting to any URL a user supplies. Attackers use it for phishing,
so validate the target.