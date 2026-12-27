
# Module 12: Flask Cookies – Interview Questions

## Beginner Questions

### 1. What are cookies?

**Answer:** Cookies are small pieces of data stored by a browser for a website. The browser sends matching cookies with subsequent requests.

### 2. How do you create a cookie in Flask?

**Answer:** Use `make_response()` and `response.set_cookie()`.

### 3. How do you read cookies in Flask?

**Answer:** Use `request.cookies.get("cookie_name")`.

### 4. How do you delete a cookie?

**Answer:** Use `response.delete_cookie("cookie_name")`.

### 5. What is the purpose of make_response()?

**Answer:** It creates a Flask response object that can be modified before returning it, including adding cookies and headers.

## Intermediate Questions

### 6. What is max_age?

**Answer:** It specifies the cookie lifetime in seconds.

### 7. What is HttpOnly?

**Answer:** It prevents JavaScript running in the browser from accessing that cookie through APIs such as `document.cookie`.

### 8. What is the Secure cookie flag?

**Answer:** It instructs the browser to send the cookie only over secure connections, typically HTTPS.

### 9. What is SameSite?

**Answer:** It controls when browsers send cookies with cross-site requests. Common values are Strict, Lax, and None.

### 10. Can cookies store passwords?

**Answer:** Passwords should not be stored directly in cookies. Use secure authentication and appropriate server-side password hashing.

## Advanced Questions

### 11. What is the difference between cookies and sessions?

**Answer:** Cookies are browser-stored data. Flask's default session mechanism stores signed session data in a browser cookie, while other session implementations can use server-side storage.

### 12. Are cookies encrypted?

**Answer:** No. Cookies are not automatically encrypted. HTTPS protects them during transmission, but does not make their stored values confidential.

### 13. What happens if a cookie expires?

**Answer:** The browser generally stops sending the expired cookie and removes it according to its cookie handling rules.

### 14. What is a session cookie?

**Answer:** A cookie without a persistent expiration time is generally treated as a browser-session cookie.

### 15. Why should we use HttpOnly and Secure?

**Answer:** HttpOnly reduces JavaScript access to cookies, while Secure restricts transmission to secure connections. Both help protect cookies when configured correctly.
