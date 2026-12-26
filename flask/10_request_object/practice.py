
"""
=========================================================
Module 10: Flask Request Object
Topic: Handling Incoming HTTP Requests
=========================================================
"""

from flask import Flask, request, render_template_string

app = Flask(__name__)


# -------------------------------------------------------
# 1. Home Route
# -------------------------------------------------------

@app.route("/")
def home():

    return """
    <h1>Flask Request Object</h1>

    <h3>Available Endpoints</h3>

    <ul>
        <li><a href="/method">Request Method</a></li>
        <li><a href="/search?keyword=python&location=chennai">Query Parameters</a></li>
        <li><a href="/headers">Request Headers</a></li>
        <li><a href="/path-info">Request Path</a></li>
        <li><a href="/url-info">Request URL</a></li>
        <li><a href="/client-info">Client Information</a></li>
    </ul>

    <h3>Login Form</h3>

    <form action="/login" method="POST">
        <input type="text" name="username"
               placeholder="Enter username" required>

        <br><br>

        <input type="password" name="password"
               placeholder="Enter password" required>

        <br><br>

        <button type="submit">Login</button>
    </form>
    """


# -------------------------------------------------------
# 2. Request Method
# -------------------------------------------------------

@app.route("/method", methods=["GET", "POST"])
def method_info():

    return {
        "request_method": request.method
    }


# -------------------------------------------------------
# 3. Query Parameters
# -------------------------------------------------------

@app.route("/search")
def search():

    keyword = request.args.get("keyword", "Not provided")
    location = request.args.get("location", "Not provided")

    return {
        "keyword": keyword,
        "location": location
    }


# -------------------------------------------------------
# 4. Form Data
# -------------------------------------------------------

@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username")
    password = request.form.get("password")

    # Demo only: never return or log passwords in production.
    return {
        "username": username,
        "message": "Form submitted successfully"
    }


# -------------------------------------------------------
# 5. JSON Data
# -------------------------------------------------------

@app.route("/api/user", methods=["POST"])
def create_user():

    data = request.get_json(silent=True)

    if data is None:
        return {
            "error": "Valid JSON data is required"
        }, 400

    return {
        "message": "JSON received successfully",
        "received_data": data
    }


# -------------------------------------------------------
# 6. Request Headers
# -------------------------------------------------------

@app.route("/headers")
def headers():

    return {
        "user_agent": request.headers.get("User-Agent"),
        "content_type": request.headers.get("Content-Type"),
        "accept": request.headers.get("Accept")
    }


# -------------------------------------------------------
# 7. Request Path
# -------------------------------------------------------

@app.route("/path-info")
def path_info():

    return {
        "path": request.path
    }


# -------------------------------------------------------
# 8. Request URL
# -------------------------------------------------------

@app.route("/url-info")
def url_info():

    return {
        "url": request.url
    }


# -------------------------------------------------------
# 9. Client Information
# -------------------------------------------------------

@app.route("/client-info")
def client_info():

    return {
        "remote_address": request.remote_addr
    }


# -------------------------------------------------------
# 10. Check JSON Content Type
# -------------------------------------------------------

@app.route("/check-json", methods=["POST"])
def check_json():

    return {
        "is_json": request.is_json
    }


# -------------------------------------------------------
# 11. Complete Request Information
# -------------------------------------------------------

@app.route("/request-info")
def request_info():

    return {
        "method": request.method,
        "path": request.path,
        "url": request.url,
        "query_parameters": request.args.to_dict(),
        "user_agent": request.headers.get("User-Agent"),
        "remote_address": request.remote_addr,
        "is_json": request.is_json
    }


# -------------------------------------------------------
# Main
# -------------------------------------------------------

if __name__ == "__main__":

    print("=" * 55)
    print("Flask Request Object Practice")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
