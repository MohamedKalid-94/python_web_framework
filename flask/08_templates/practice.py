
"""
=========================================================
Module 08: Flask Templates
Topic: Jinja2 and render_template()
=========================================================
"""
from flask import Flask, render_template
app = Flask(__name__)

# -------------------------------------------------------
# 1. Home Route
# -------------------------------------------------------
@app.route("/")
def home():
    return render_template(
        "index.html",
        title="ITJobRadar",
        message="Discover. Apply. Grow."
    )

# -------------------------------------------------------
# 2. About Route
# -------------------------------------------------------
@app.route("/about")
def about():
    return render_template("about.html")

# -------------------------------------------------------
# 3. Profile Route
# -------------------------------------------------------
@app.route("/profile")
def profile():
    return render_template(
        "profile.html",
        username="Kalid",
        role="Senior Developer",
        experience=8,
        skills=["Python", "Django", "Flask", "FastAPI"]
    )

# -------------------------------------------------------
# 4. Users Route
# -------------------------------------------------------
@app.route("/users")
def users():
    user_list = [
        {"id": 1, "name": "John", "role": "Developer"},
        {"id": 2, "name": "David", "role": "Tester"},
        {"id": 3, "name": "Ravi", "role": "Business Analyst"}
    ]
    return render_template("users.html",users=user_list)

# -------------------------------------------------------
# 5. Dashboard Route
# -------------------------------------------------------
@app.route("/dashboard")
def dashboard():
    dashboard_data = {
        "username": "Kalid",
        "total_jobs": 120,
        "applied_jobs": 15,
        "interviews": 4,
        "is_active": True
    }
    return render_template("dashboard.html",data=dashboard_data)

# -------------------------------------------------------
# 6. Main Function
# -------------------------------------------------------
def main():
    print("Starting Flask Templates Practice...")
    print("Open: http://127.0.0.1:5001/")
    app.run(host="127.0.0.1",port=5001,debug=True)

if __name__ == "__main__":
    main()