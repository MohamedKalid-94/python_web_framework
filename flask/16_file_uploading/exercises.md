"""
=========================================================
Module 16: Flask File Uploading
Practical Exercises
=========================================================
"""
import os
import uuid

from flask import Flask,request,jsonify, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = os.path.join(app.root_path,"exercise_uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
ALLOWED_EXTENSIONS = {"pdf","png","jpg","jpeg","txt"}

def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )

# -------------------------------------------------------
# Exercise 1: Basic File Upload
# -------------------------------------------------------
@app.route("/exercise1", methods=["GET", "POST"])
def exercise1():

    if request.method == "POST":
        file = request.files.get("file")
        if not file or not file.filename:
            return "No file selected", 400
        filename = secure_filename(file.filename)
        if not filename:
            return "Invalid filename", 400
        file.save(os.path.join(app.config["UPLOAD_FOLDER"],filename))
        return {"message": "File uploaded","filename": filename}

    return """
        <h1>Basic File Upload</h1>
        <form method="POST" enctype="multipart/form-data">
            <input type="file" name="file">
            <button type="submit">Upload</button>
        </form>
    """

# -------------------------------------------------------
# Exercise 2: Extension Validation
# -------------------------------------------------------
@app.route("/exercise2", methods=["POST"])
def exercise2():
    file = request.files.get("file")
    if not file or not file.filename:
        return "No file selected", 400
    if not allowed_file(file.filename):
        return "File type not allowed", 400

    return {
        "message": "File extension accepted",
        "filename": secure_filename(file.filename)
    }

# -------------------------------------------------------
# Exercise 3: Upload with Unique Filename
# -------------------------------------------------------
@app.route("/exercise3", methods=["POST"])
def exercise3():
    file = request.files.get("file")
    if not file or not file.filename:
        return "No file selected", 400
    if not allowed_file(file.filename):
        return "Invalid file type", 400
    original = secure_filename(file.filename)

    if not original:
        return "Invalid filename", 400
    extension = original.rsplit(".", 1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{extension}"

    file.save(os.path.join(app.config["UPLOAD_FOLDER"],filename))
    return {
        "original_filename": original,
        "stored_filename": filename
    }

# -------------------------------------------------------
# Exercise 4: Download File
# -------------------------------------------------------
@app.route("/exercise4/<filename>")
def exercise4(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"],
        filename,as_attachment=True)

# -------------------------------------------------------
# Exercise 5: Display File Information
# -------------------------------------------------------
@app.route("/exercise5", methods=["POST"])
def exercise5():
    file = request.files.get("file")
    if not file or not file.filename:
        return "No file selected", 400
    return {
        "filename": file.filename,
        "content_type": file.content_type
    }

if __name__ == "__main__":
    print("Running Module 16 Exercises")
    print("Open: http://127.0.0.1:5002/")

    app.run(host="127.0.0.1",port=5002,debug=True)