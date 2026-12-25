
"""
=========================================================
Module 05: Flask Variable Rules
Topic: Dynamic URL Parameters and Converters
=========================================================
"""
from flask import Flask
app = Flask(__name__)

# -------------------------------------------------------
# 1. Home Route
# -------------------------------------------------------
@app.route("/")
def home():
    return """
    <h1>Flask Variable Rules</h1>
    <p>Learn dynamic URL parameters.</p>
    """

# -------------------------------------------------------
# 2. String Converter
# URL: /user/Kalid
# -------------------------------------------------------
@app.route("/user/<string:username>")
def user_profile(username):
    return f"""
    <h1>User Profile</h1>
    <p>Welcome, {username}!</p>
    """

# -------------------------------------------------------
# 3. Integer Converter
# URL: /student/101
# -------------------------------------------------------
@app.route("/student/<int:student_id>")
def student(student_id):
    return {
        "student_id": student_id,
        "data_type": type(student_id).__name__,
        "message": "Student details"
    }

# -------------------------------------------------------
# 4. Float Converter
# URL: /price/499.50
# -------------------------------------------------------
@app.route("/price/<float:amount>")
def price(amount):
    return {
        "price": amount,
        "data_type": type(amount).__name__
    }

# -------------------------------------------------------
# 5. Path Converter
# URL: /files/docs/python/notes
# -------------------------------------------------------
@app.route("/files/<path:filename>")
def files(filename):
    return {
        "file_path": filename,
        "message": "Path captured successfully"
    }

# -------------------------------------------------------
# 6. Multiple URL Parameters
# URL: /product/101/laptop
# -------------------------------------------------------
@app.route("/product/<int:product_id>/<string:name>")
def product(product_id, name):
    return {
        "product_id": product_id,
        "product_name": name
    }

# -------------------------------------------------------
# 7. Any Converter
# URL: /category/software
# -------------------------------------------------------
@app.route("/category/<any(software,testing,data):category>")
def category(category):
    return {
        "category": category,
        "message": "Valid IT category"
    }

# -------------------------------------------------------
# 8. UUID Converter
# Example URL:
# /order/12345678-1234-5678-1234-567812345678
# -------------------------------------------------------
@app.route("/order/<uuid:order_id>")
def order(order_id):
    return {
        "order_id": str(order_id),
        "data_type": type(order_id).__name__
    }

# -------------------------------------------------------
# 9. Main Function
# -------------------------------------------------------
def main():
    print("Starting Flask Variable Rules Practice...")
    print("Open: http://127.0.0.1:5001/")

    app.run(host="127.0.0.1",port=5001,debug=True)

if __name__ == "__main__":
    main()