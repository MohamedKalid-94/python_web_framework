"""
=========================================================
Module 11: Flask Form Data to Template
Project: ITJobRadar Job Application Form
=========================================================
"""
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for
)
app = Flask(__name__)

# -------------------------------------------------------
# 1. Home Page
# -------------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html",title="ITJobRadar - Job Application")

# -------------------------------------------------------
# 2. Job Application Form
# -------------------------------------------------------
@app.route("/application")
def application():
    return render_template("application.html",title="Job Application")

# -------------------------------------------------------
# 3. Handle Form Submission
# -------------------------------------------------------
@app.route("/submit-application", methods=["POST"])
def submit_application():

    # Read form data
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    job_role = request.form.get("job_role", "").strip()
    experience = request.form.get("experience", "").strip()
    skills = request.form.get("skills", "").strip()

    # Server-side validation
    if not all([name, email, phone, job_role, experience, skills]):
        return render_template(
            "application.html",
            title="Job Application",
            error="All fields are required."
        ), 400

    if "@" not in email:
        return render_template(
            "application.html",
            title="Job Application",
            error="Please enter a valid email address."
        ), 400

    # Store submitted values in a dictionary
    applicant = {
        "name": name,
        "email": email,
        "phone": phone,
        "job_role": job_role,
        "experience": experience,
        "skills": skills
    }

    # Display submitted information
    return render_template(
        "success.html",
        title="Application Submitted",
        applicant=applicant
    )

# -------------------------------------------------------
# 4. Success Page
# -------------------------------------------------------
@app.route("/success")
def success():
    return redirect(url_for("home"))

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("ITJobRadar - Flask Form Practice")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")
    app.run(host="127.0.0.1",port=5001,debug=True)