"""
=========================================================
Module 14: Flask Redirects and Error Handling
Project: ITJobRadar Job Portal
=========================================================
"""
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    abort
)
app = Flask(__name__)
app.secret_key = "local-development-key-change-this"

# -------------------------------------------------------
# Sample Job Data
# -------------------------------------------------------
jobs = {
    1: {
        "title": "Python Developer",
        "company": "ABC Technologies",
        "location": "Chennai"
    },
    2: {
        "title": "Django Developer",
        "company": "XYZ Solutions",
        "location": "Bengaluru"
    }
}

# -------------------------------------------------------
# 1. Home Page
# -------------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html",jobs=jobs)

# -------------------------------------------------------
# 2. Login Page
# -------------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if not username:
            return render_template(
                "login.html",
                error="Username is required"
            ), 400
        session["username"] = username

        # Redirect to dashboard after login.
        return redirect(url_for("dashboard"))
    return render_template("login.html")

# -------------------------------------------------------
# 3. Dashboard
# -------------------------------------------------------
@app.route("/dashboard")
def dashboard():
    username = session.get("username")
    if not username:
        return redirect(url_for("login"))
    return render_template("dashboard.html",username=username)

# -------------------------------------------------------
# 4. Logout
# -------------------------------------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

# -------------------------------------------------------
# 5. Redirect to Job Details
# -------------------------------------------------------
@app.route("/job/<int:job_id>")
def job_details(job_id):
    job = jobs.get(job_id)
    if job is None:
        abort(404)
    return render_template("job.html",job=job,job_id=job_id)

# -------------------------------------------------------
# 6. Permanent Redirect Example
# -------------------------------------------------------
@app.route("/old-home")
def old_home():
    return redirect(url_for("home"),code=301)

# -------------------------------------------------------
# 7. Temporary Redirect Example
# -------------------------------------------------------
@app.route("/temporary-home")
def temporary_home():
    return redirect(url_for("home"),code=302)

# -------------------------------------------------------
# 8. Post/Redirect/Get Example
# -------------------------------------------------------
@app.route("/submit-feedback", methods=["GET", "POST"])
def submit_feedback():
    if request.method == "POST":
        feedback = request.form.get("feedback", "").strip()
        if not feedback:
            return "Feedback is required", 400
        session["last_feedback"] = feedback
        return redirect(url_for("feedback_success"),code=303)
    return """
        <h1>Feedback Form</h1>
        <form method="POST">
            <textarea
                name="feedback"
                placeholder="Enter your feedback"
                required
            ></textarea>
            <button type="submit">Submit</button>
        </form>
    """

@app.route("/feedback-success")
def feedback_success():
    return {
        "message": "Feedback submitted successfully",
        "feedback": session.get("last_feedback")
    }

# -------------------------------------------------------
# 9. Abort Example
# -------------------------------------------------------
@app.route("/admin")
def admin():
    if not session.get("username"):
        abort(403)
    return {"message": "Welcome to the admin area"}

# -------------------------------------------------------
# 10. Custom 404 Error Handler
# -------------------------------------------------------
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

# -------------------------------------------------------
# 11. Custom 403 Error Handler
# -------------------------------------------------------
@app.errorhandler(403)
def forbidden(error):
    return {
        "error": "Access denied",
        "message": "You do not have permission to access this page"
    }, 403

# -------------------------------------------------------
# 12. Custom 500 Error Handler
# -------------------------------------------------------
@app.errorhandler(500)
def internal_server_error(error):
    return render_template("500.html"), 500

# -------------------------------------------------------
# 13. Python Exception Handling
# -------------------------------------------------------
@app.route("/divide/<int:a>/<int:b>")
def divide(a, b):
    try:
        result = a / b
        return {
            "first_number": a,
            "second_number": b,
            "result": result
        }
    except ZeroDivisionError:
        return {"error": "Cannot divide by zero"}, 400

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("ITJobRadar - Redirects and Error Handling")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")

    app.run(host="127.0.0.1",port=5001,debug=True)