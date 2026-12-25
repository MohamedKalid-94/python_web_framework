"""
=========================================================
Module 03: Flask Application
File: practice.py
=========================================================

Purpose:
Understand Flask application creation and execution.
Run:
python practice.py
Open:
http://127.0.0.1:5000/
=========================================================
"""

from flask import Flask

# =========================================================
# 1. Creating Flask Application
# =========================================================
app = Flask(__name__)
# =========================================================
# 2. Understanding Application Configuration
# =========================================================
app.config["DEBUG"] = True
app.config["TESTING"] = False
# Development-only example.
# Replace with an environment variable for real projects.
app.config["SECRET_KEY"] = "development-only-key"

def configuration_demo():
    print("\n1. APPLICATION CONFIGURATION")
    print("Debug:", app.config["DEBUG"])
    print("Testing:", app.config["TESTING"])
    print("Secret Key Configured:",
          bool(app.config["SECRET_KEY"]))

# =========================================================
# 3. Understanding Application Instance
# =========================================================
def application_instance_demo():
    print("\n2. APPLICATION INSTANCE")
    print("Application:", app)
    print("Application Type:", type(app))
    print("Import Name:", app.import_name)
# =========================================================
# 4. Understanding __name__
# =========================================================

def name_demo():
    print("\n3. UNDERSTANDING __name__")
    print("Current Module Name:", __name__)

    if __name__ == "__main__":
        print("File is executed directly.")
    else:
        print("File is imported as a module.")

# =========================================================
# 5. Flask Application Routes
# =========================================================

@app.route("/")
def home():
    return """
    <h1>Welcome to Flask!</h1>
    <p>This is your first Flask application.</p>
    """

@app.route("/about")
def about():
    return """
    <h1>About</h1>
    <p>Learning Flask step by step.</p>
    """

@app.route("/health")
def health():
    return {
        "application": "Flask Practice",
        "status": "Running",
        "module": "03_application"
    }

# =========================================================
# 6. Understanding Host and Port
# =========================================================
def server_configuration_demo():
    print("\n4. SERVER CONFIGURATION")
    print("Default Host: 127.0.0.1")
    print("Default Port: 5000")
    print("Application URL: http://127.0.0.1:5000/")

# =========================================================
# MAIN FUNCTION
# =========================================================

def main():
    print("=" * 60)
    print("MODULE 03 - FLASK APPLICATION")
    print("=" * 60)

    configuration_demo()
    application_instance_demo()
    name_demo()
    server_configuration_demo()

    print("\nStarting Flask Development Server...")
    print("Open: http://127.0.0.1:5000/")
    print("Press CTRL+C to stop the server.")

    app.run(host="127.0.0.1",port=5000,debug=True)

if __name__ == "__main__":
    main()