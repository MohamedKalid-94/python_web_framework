
"""
=========================================================
Module 11: Form Data to Template
Practical Exercises
=========================================================
"""

from flask import Flask, request, render_template_string

app = Flask(__name__)


# -------------------------------------------------------
# Exercise 1: Basic Form Submission
# -------------------------------------------------------

@app.route("/exercise1", methods=["GET", "POST"])
def exercise1():

    if request.method == "POST":

        name = request.form.get("name", "").strip()

        return render_template_string(
            """
            <h1>Welcome {{ name }}</h1>
            <p>Your form was submitted successfully.</p>
            """,
            name=name
        )

    return """
        <h1>Basic Registration</h1>

        <form method="POST">

            <input type="text" name="name"
                   placeholder="Enter your name" required>

            <button type="submit">Submit</button>

        </form>
    """


# -------------------------------------------------------
# Exercise 2: Contact Form
# -------------------------------------------------------

@app.route("/exercise2", methods=["GET", "POST"])
def exercise2():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        return {
            "name": name,
            "email": email,
            "message": message
        }

    return """
        <h1>Contact Form</h1>

        <form method="POST">

            <input name="name" placeholder="Name" required>

            <input name="email" type="email"
                   placeholder="Email" required>

            <textarea name="message"
                      placeholder="Message" required></textarea>

            <button type="submit">Send</button>

        </form>
    """


# -------------------------------------------------------
# Exercise 3: Job Search Form
# -------------------------------------------------------

@app.route("/exercise3", methods=["GET", "POST"])
def exercise3():

    if request.method == "POST":

        keyword = request.form.get("keyword")
        location = request.form.get("location")

        return render_template_string(
            """
            <h1>Job Search Results</h1>

            <p>Keyword: {{ keyword }}</p>
            <p>Location: {{ location }}</p>
            """,
            keyword=keyword,
            location=location
        )

    return """
        <h1>Search Jobs</h1>

        <form method="POST">

            <input name="keyword" placeholder="Job keyword">

            <input name="location" placeholder="Location">

            <button type="submit">Search</button>

        </form>
    """


if __name__ == "__main__":

    print("Running Module 11 Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(
        host="127.0.0.1",
        port=5002,
        debug=True
    )
