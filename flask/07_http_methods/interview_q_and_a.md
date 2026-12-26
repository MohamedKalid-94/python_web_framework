
# Module 07 – Flask HTTP Methods Interview Questions

## Beginner Level

### 1. What are HTTP methods?

HTTP methods define the action a client wants to perform
on a server resource.

### 2. What is GET?

GET retrieves information from the server.

### 3. What is POST?

POST submits data to the server and is commonly used
to create a resource.

### 4. What is PUT?

PUT is generally used to replace a resource.

### 5. What is PATCH?

PATCH is used to partially update a resource.

### 6. What is DELETE?

DELETE is used to remove a resource.

## Intermediate Level

### 7. Which HTTP method does Flask allow by default?

Flask routes allow GET by default. HEAD and OPTIONS
are also handled automatically under normal route configuration.

### 8. How do you enable POST in Flask?

    @app.route("/users", methods=["POST"])
    def create_user():
        return "User created"

### 9. What is request.method?

It provides the HTTP method used for the current request.

### 10. What is the difference between PUT and PATCH?

PUT generally replaces a complete resource representation.
PATCH applies a partial update.

### 11. What is the difference between 200 and 201?

200 means the request succeeded.
201 means a resource was created successfully.

### 12. What is a 405 status code?

405 means Method Not Allowed. The route exists,
but it does not allow the HTTP method used.

### 13. What is an idempotent method?

An idempotent method has the same intended effect
when the same request is repeated.

GET, PUT and DELETE are defined as idempotent methods.

## Practical Interview Task

Build a simple Flask user API supporting:

1. GET all users
2. GET a user by ID
3. POST a new user
4. PUT user details
5. PATCH selected user fields
6. DELETE a user

Return appropriate HTTP status codes.
