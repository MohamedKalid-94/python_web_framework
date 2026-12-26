"""
=========================================================
Module 06: Flask URL Building
Topic: Using url_for()
=========================================================
"""

from flask import Flask, url_for, redirect, request

app = Flask(__name__)

# -------------------------------------------------------
# 1. Home Route
# -------------------------------------------------------
@app.route("/")
def home():
    return """
    <h1>Flask URL Building</h1>
    <p>Learn how to generate URLs dynamically.</p>
    <a href="/links">View Generated Links</a>
    """

# -------------------------------------------------------
# 2. About Route
# -------------------------------------------------------
@app.route("/about")
def about():
    return "<h1>About Page</h1>"

# -------------------------------------------------------
# 3. User Route
# URL: /user/Kalid
# -------------------------------------------------------
@app.route("/user/<string:username>")
def user(username):
    return f"<h1>Welcome, {username}!</h1>"

# -------------------------------------------------------
# 4. Product Route
# URL: /product/101/Laptop
# -------------------------------------------------------
@app.route("/product/<int:product_id>/<string:name>")
def product(product_id, name):
    return {"product_id": product_id,"product_name": name}

# -------------------------------------------------------
# 5. Search Route
# URL: /search?q=python&page=2
# -------------------------------------------------------
@app.route("/search")
def search():
    query = request.args.get("q", "")
    page = request.args.get("page", "1")
    return {"search_query": query, "page": page}

# -------------------------------------------------------
# 6. Custom Endpoint
# -------------------------------------------------------
@app.route("/company", endpoint="company_page")
def company():
    return "<h1>Company Page</h1>"

# -------------------------------------------------------
# 7. Redirect Route
# -------------------------------------------------------
@app.route("/old-home")
def old_home():
    return redirect(url_for("home"))

# -------------------------------------------------------
# 8. URL Generation Demonstration
# -------------------------------------------------------
@app.route("/links")
def links():
    home_url = url_for("home")
    about_url = url_for("about")
    user_url = url_for("user",username="Kalid")
    product_url = url_for("product", product_id=101,name="Laptop")
    search_url = url_for("search",q="python",page=2)
    company_url = url_for("company_page")

    return f"""
    <h1>Generated URLs using url_for()</h1>
    <p>Home: {home_url}</p>
    <p>About: {about_url}</p>
    <p>User: {user_url}</p>
    <p>Product: {product_url}</p>
    <p>Search: {search_url}</p>
    <p>Company: {company_url}</p>
    """

# -------------------------------------------------------
# 9. Main Function
# -------------------------------------------------------
def main():
    print("Starting Flask URL Building Practice...")
    print("Open: http://127.0.0.1:5000/")
    app.run(host="127.0.0.1",port=5000,debug=True)

if __name__ == "__main__":
    main()