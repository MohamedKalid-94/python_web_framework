"""
=========================================================
Module 04: Flask Routing
Topic: Creating Multiple Routes
=========================================================
"""
from flask import Flask

# -------------------------------------------------------
# 1. Create Flask Application
# -------------------------------------------------------
app = Flask(__name__)

# -------------------------------------------------------
# 2. Home Route
# URL: http://127.0.0.1:5001/
# -------------------------------------------------------
@app.route("/")
def home():
    return """
    <h1>Welcome to ITJobRadar</h1>
    <p>Discover. Apply. Grow.</p>
    """

# -------------------------------------------------------
# 3. About Route
# URL: http://127.0.0.1:5001/about
# -------------------------------------------------------
@app.route("/about")
def about():
    return """
    <h1>About ITJobRadar</h1>
    <p>Your IT career and job update platform.</p>
    """

# -------------------------------------------------------
# 4. Contact Route
# URL: http://127.0.0.1:5001/contact
# -------------------------------------------------------
@app.route("/contact")
def contact():
    return """
    <h1>Contact Us</h1>
    <p>Email: support@example.com</p>
    """

# -------------------------------------------------------
# 5. Services Route
# URL: http://127.0.0.1:5001/services
# -------------------------------------------------------
@app.route("/services")
def services():
    return """
    <h1>Our Services</h1>
    <ul>
        <li>IT Job Updates</li>
        <li>Career Guidance</li>
        <li>Interview Preparation</li>
    </ul>
    """

# -------------------------------------------------------
# 6. Health Route
# URL: http://127.0.0.1:5001/health
# -------------------------------------------------------
@app.route("/health")
def health():
    return {
        "application": "ITJobRadar Flask Practice",
        "status": "Running",
        "module": "04_routing"
    }

# -------------------------------------------------------
# 7. Custom Endpoint
# URL: http://127.0.0.1:5001/company
# -------------------------------------------------------
@app.route("/company", endpoint="company_page")
def company():
    return "<h1>Company Information</h1>"

# -------------------------------------------------------
# 8. Display Registered Routes
# -------------------------------------------------------
def display_routes():
    print("\nRegistered Flask Routes")
    print("=" * 40)
    for rule in app.url_map.iter_rules():
        print(
            f"URL: {rule} | "
            f"Endpoint: {rule.endpoint} | "
            f"Methods: {rule.methods}"
        )

# -------------------------------------------------------
# 9. Main Function
# -------------------------------------------------------
def main():
    display_routes()
    print("\nStarting Flask Application...")
    print("Open: http://127.0.0.1:5001/")
    app.run(host="127.0.0.1",port=5001,debug=True)

if __name__ == "__main__":
    main()