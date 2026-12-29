# Interview Q&A: Cookies

### 1. What is a cookie?
Small data kept by the browser and sent with matching requests.

### 2. Why are cookies needed?
HTTP is stateless, so cookies help link requests together.

### 3. What does `httponly` protect against?
Scripts reading the cookie, which limits theft through XSS.

### 4. What does `secure` do?
The cookie is sent only over HTTPS.

### 5. Cookie vs session in Flask?
A cookie value is plain and editable. The default Flask session is also
stored in a cookie but is signed, so tampering is detected. It is not
encrypted.

### 6. Why use `make_response()`?
It gives a response object on which cookies and headers can be set.