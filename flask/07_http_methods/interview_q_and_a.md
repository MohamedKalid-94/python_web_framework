# Interview Q&A: HTTP Methods

### 1. GET vs POST?
GET reads data and puts parameters in the URL. POST sends data in the
body to create or process something.

### 2. PUT vs PATCH?
PUT replaces the whole resource. PATCH changes part of it.

### 3. What is idempotent?
Repeating the request has the same effect as doing it once. GET, PUT and
DELETE are idempotent; POST is not by default.

### 4. Why redirect after POST?
It stops the form being submitted again on refresh.

### 5. What do 201 and 204 mean?
201 means created. 204 means success with no content.

### 6. Is POST secure by itself?
No. Data is hidden from the URL, but you still need HTTPS.