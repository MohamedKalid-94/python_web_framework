
"""
=========================================================
Module 01: Flask Overview
File: practice.py
=========================================================
Purpose: Understand basic concepts behind Flask and web development.
Note: These are Python demonstrations, not Flask applications.
"""

# =========================================================
# 1. Understanding a Web Framework
# =========================================================
def web_framework_demo():
    print("\n1. WEB FRAMEWORK DEMONSTRATION")

    request = {
        "method": "GET",
        "path": "/home",
        "client": "Browser"
    }
    print("Incoming Request:", request)

# =========================================================
# 2. Understanding URL Routing
# =========================================================

def home():
    return "Welcome to Flask!"

def about():
    return "About Flask Framework"

def routing_demo():
    print("\n2. ROUTING DEMONSTRATION")

    routes = {
        "/": home,
        "/about": about
    }

    requested_path = "/about"

    if requested_path in routes:
        response = routes[requested_path]()
        print("Response:", response)
    else:
        print("404 - Page Not Found")

# =========================================================
# 3. Understanding HTTP Methods
# =========================================================

def http_methods_demo():
    print("\n3. HTTP METHODS")

    methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]

    for method in methods:
        print("HTTP Method:", method)

# =========================================================
# 4. Understanding Request and Response
# =========================================================

def request_response_demo():
    print("\n4. REQUEST AND RESPONSE")

    request = {
        "method": "GET",
        "path": "/students"
    }

    response = {
        "status_code": 200,
        "message": "Students retrieved successfully"
    }

    print("Request:", request)
    print("Response:", response)

# =========================================================
# 5. Understanding Dynamic Data
# =========================================================

def dynamic_data_demo():
    print("\n5. DYNAMIC DATA")

    username = "Developer"

    html_content = f"""
    <html>
        <body>
            <h1>Welcome {username}</h1>
        </body>
    </html>
    """

    print(html_content)

# =========================================================
# Main Function
# =========================================================

def main():

    print("=" * 55)
    print("MODULE 01 - FLASK OVERVIEW")
    print("=" * 55)

    web_framework_demo()
    routing_demo()
    http_methods_demo()
    request_response_demo()
    dynamic_data_demo()

if __name__ == "__main__":
    main()