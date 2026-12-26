
# Flask HTTP Methods – Notes

## 1. What is HTTP?

HTTP stands for Hypertext Transfer Protocol.

It is a communication protocol used between clients
and servers.

Example:

Browser -> HTTP Request -> Flask Server
Browser <- HTTP Response <- Flask Server

## 2. What are HTTP Methods?

HTTP methods describe the action a client wants to perform
on a server resource.

Common methods:

| Method | Purpose |
|--------|---------|
| GET | Retrieve data |
| POST | Create or submit data |
| PUT | Replace a resource |
| PATCH | Partially update a resource |
| DELETE | Delete a resource |

## 3. GET Method

GET is used to retrieve information.

Example:

    @app.route("/users", methods=["GET"])
    def get_users():
        return {"users": ["John", "David"]}

GET requests should not modify server-side data.

## 4. POST Method

POST is commonly used to create or submit data.

Example:

    @app.route("/users", methods=["POST"])
    def create_user():
        return {"message": "User created"}, 201

POST requests commonly carry data in the request body.

## 5. PUT Method

PUT is generally used to replace an existing resource.

Example:

    @app.route("/users/<int:user_id>", methods=["PUT"])
    def update_user(user_id):
        return {"message": f"User {user_id} replaced"}

## 6. PATCH Method

PATCH is used to partially update a resource.

Example:

    @app.route("/users/<int:user_id>", methods=["PATCH"])
    def patch_user(user_id):
        return {"message": f"User {user_id} partially updated"}

## 7. DELETE Method

DELETE is used to remove a resource.

Example:

    @app.route("/users/<int:user_id>", methods=["DELETE"])
    def delete_user(user_id):
        return {"message": f"User {user_id} deleted"}

## 8. Defining Multiple Methods

We can allow more than one method on a route.

    @app.route("/profile", methods=["GET", "POST"])
    def profile():
        if request.method == "GET":
            return "View Profile"

        if request.method == "POST":
            return "Create Profile"

## 9. Using request.method

Flask provides request.method to identify the HTTP method
used by the client.

Example:

    from flask import request

    @app.route("/test", methods=["GET", "POST"])
    def test():
        return {
            "method": request.method
        }

## 10. HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 500 | Internal Server Error |

## 11. Important Concepts

### Safe Method
GET is a safe method because it should not change
the server's application state.

### Idempotent Method
An idempotent method produces the same intended effect
when repeated with the same request.

GET, PUT and DELETE are defined as idempotent.
POST is generally not idempotent.

PATCH is not guaranteed to be idempotent.

## 12. Important Points

- HTTP methods define the intended request action.
- Flask routes accept GET by default.
- Other methods must be enabled explicitly.
- request.method identifies the current method.
- A method not allowed by a route normally returns 405.
