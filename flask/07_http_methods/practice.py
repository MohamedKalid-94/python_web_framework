"""
=========================================================
Module 07: Flask HTTP Methods
Topic: GET, POST, PUT, PATCH and DELETE
=========================================================
"""
from flask import Flask, request

app = Flask(__name__)
# -------------------------------------------------------
# Temporary In-Memory Data
# -------------------------------------------------------
users = {
    1: {"name": "John", "role": "Developer"},
    2: {"name": "David", "role": "Tester"}
}

# -------------------------------------------------------
# 1. Home Route
# GET
# -------------------------------------------------------
@app.route("/", methods=["GET"])
def home():
    return {"application": "Flask HTTP Methods","status": "Running"}

# -------------------------------------------------------
# 2. GET All Users
# URL: /users
# -------------------------------------------------------
@app.route("/users", methods=["GET"])
def get_users():
    return {"users": users}

# -------------------------------------------------------
# 3. GET Single User
# URL: /users/1
# -------------------------------------------------------
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    if user is None:
        return {"error": "User not found"}, 404
    return {"user_id": user_id,"user": user}

# -------------------------------------------------------
# 4. POST - Create User
# URL: POST /users
# -------------------------------------------------------
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return {"error": "JSON object required"}, 400
    name = data.get("name")
    role = data.get("role")

    if not name or not role:
        return {"error": "Name and role are required"}, 400
    new_id = max(users.keys(), default=0) + 1
    users[new_id] = {"name": name,"role": role}

    return {
        "message": "User created successfully",
        "user_id": new_id,
        "user": users[new_id]
    }, 201

# -------------------------------------------------------
# 5. PUT - Replace User
# URL: PUT /users/1
# -------------------------------------------------------
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return {"error": "User not found"}, 404
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return {"error": "JSON object required"}, 400

    name = data.get("name")
    role = data.get("role")
    if not name or not role:
        return {"error": "Name and role are required for PUT"}, 400

    users[user_id] = {"name": name,"role": role}
    return {
        "message": "User replaced successfully",
        "user": users[user_id]
    }, 200

# -------------------------------------------------------
# 6. PATCH - Partially Update User
# URL: PATCH /users/1
# -------------------------------------------------------
@app.route("/users/<int:user_id>", methods=["PATCH"])
def patch_user(user_id):
    if user_id not in users:
        return {"error": "User not found"}, 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return {"error": "Non-empty JSON object required"}, 400
    allowed_fields = {"name", "role"}
    if not set(data).issubset(allowed_fields):
        return {"error": "Unsupported field"}, 400
    users[user_id].update(data)

    return {
        "message": "User partially updated",
        "user": users[user_id]
    }, 200

# -------------------------------------------------------
# 7. DELETE - Delete User
# URL: DELETE /users/1
# -------------------------------------------------------
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return {"error": "User not found"}, 404
    deleted_user = users.pop(user_id)

    return {
        "message": "User deleted successfully",
        "deleted_user": deleted_user
    }, 200

# -------------------------------------------------------
# 8. Multiple Methods on One Route
# URL: GET or POST /profile
# -------------------------------------------------------
@app.route("/profile", methods=["GET", "POST"])
def profile():
    if request.method == "GET":
        return {"message": "Viewing profile"}
    if request.method == "POST":
        return {"message": "Profile submitted"}, 201

# -------------------------------------------------------
# 9. Main Function
# -------------------------------------------------------
def main():
    print("Starting Flask HTTP Methods Practice...")
    print("Open: http://127.0.0.1:5001/")
    app.run(host="127.0.0.1",port=5001,debug=True)

if __name__ == "__main__":
    main()