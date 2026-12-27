"""
=========================================================
Module 12: Flask Cookies
Project: ITJobRadar Visitor Preferences
=========================================================
"""
from flask import Flask, request, make_response
app = Flask(__name__)

# -------------------------------------------------------
# 1. Home Page
# -------------------------------------------------------
@app.route("/")
def home():
    username = request.cookies.get("username")
    location = request.cookies.get("location")

    return f"""
    <h1>ITJobRadar - Cookie Practice</h1>
    <h3>Welcome {username or "Guest"}!</h3>
    <p>Preferred Location: {location or "Not selected"}</p>
    <hr>
    <h3>Cookie Operations</h3>
    <ul>
        <li><a href="/set-cookie">Create Cookie</a></li>
        <li><a href="/get-cookie">Read Cookie</a></li>
        <li><a href="/update-cookie">Update Cookie</a></li>
        <li><a href="/all-cookies">View All Cookies</a></li>
        <li><a href="/cookie-options">Create Secure Options Demo Cookie</a></li>
        <li><a href="/delete-cookie">Delete Cookies</a></li>
    </ul>
    """

# -------------------------------------------------------
# 2. Create Cookies
# -------------------------------------------------------
@app.route("/set-cookie")
def set_cookie():
    response = make_response(
        "Username and location cookies created!"
    )
    response.set_cookie("username","Kalid",max_age=3600)
    response.set_cookie("location","Chennai",max_age=3600)
    return response

# -------------------------------------------------------
# 3. Read Cookie
# -------------------------------------------------------
@app.route("/get-cookie")
def get_cookie():
    username = request.cookies.get("username")
    location = request.cookies.get("location")
    return {"username": username,"location": location}

# -------------------------------------------------------
# 4. Update Cookie
# -------------------------------------------------------
@app.route("/update-cookie")
def update_cookie():
    response = make_response("Cookie values updated!")
    response.set_cookie("username","Mohamed",max_age=3600)
    response.set_cookie("location","Bengaluru",max_age=3600)
    return response

# -------------------------------------------------------
# 5. View All Cookies
# -------------------------------------------------------
@app.route("/all-cookies")
def all_cookies():
    return {"cookies": request.cookies.to_dict()}

# -------------------------------------------------------
# 6. Cookie Security Options Demo
# -------------------------------------------------------
@app.route("/cookie-options")
def cookie_options():
    response = make_response("Cookie with security options created!")
    response.set_cookie(
        "preference",
        "Python",
        max_age=3600,
        httponly=True,
        secure=False,  # Local HTTP practice only
        samesite="Lax"
    )
    return response

# -------------------------------------------------------
# 7. Delete Cookies
# -------------------------------------------------------
@app.route("/delete-cookie")
def delete_cookie():
    response = make_response(
        "Username, location and preference cookies deleted!"
    )
    response.delete_cookie("username")
    response.delete_cookie("location")
    response.delete_cookie("preference")
    return response

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("ITJobRadar - Flask Cookie Practice")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")

    app.run(host="127.0.0.1",port=5001,debug=True)