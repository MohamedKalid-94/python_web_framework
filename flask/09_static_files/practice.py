"""
=========================================================
Module 09: Flask Static Files
Topic: CSS, JavaScript and Images
=========================================================
"""
from flask import Flask, render_template, url_for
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
    return render_template("about.html",title="About ITJobRadar")

# -------------------------------------------------------
# 3. Gallery Route
# -------------------------------------------------------
@app.route("/gallery")
def gallery():
    return render_template("gallery.html",title="ITJobRadar Gallery")

# -------------------------------------------------------
# 4. Display Static URLs
# -------------------------------------------------------

@app.route("/static-info")
def static_info():

    return {
        "css_url": url_for(
            "static",
            filename="css/style.css"
        ),
        "js_url": url_for(
            "static",
            filename="js/script.js"
        ),
        "logo_url": url_for(
            "static",
            filename="images/logo.png"
        )
    }

# -------------------------------------------------------
# 5. Main Function
# -------------------------------------------------------
def main():
    print("Starting Flask Static Files Practice...")
    print("Open: http://127.0.0.1:5001/")
    print("\nStatic CSS URL:")
    print(url_for("static", filename="css/style.css")
          if app.config.get("SERVER_NAME") else
          "/static/css/style.css")
    app.run(host="127.0.0.1",port=5001,debug=True)

if __name__ == "__main__":
    main()