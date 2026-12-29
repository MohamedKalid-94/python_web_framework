"""
=========================================================
Module 16: Flask File Uploading
Project: ITJobRadar Resume Upload Portal
=========================================================
"""

import os
import uuid

from flask import (
    Flask,
    request,
    render_template,
    redirect,
    url_for,
    flash,
    send_from_directory,
    abort
)
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-key-change-this"
)

# Upload directory
UPLOAD_FOLDER = os.path.join(app.root_path,"uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Maximum request size: 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

# Allowed file extensions
ALLOWED_EXTENSIONS = {"pdf","doc","docx"}

# -------------------------------------------------------
# 1. Check Allowed Extension
# -------------------------------------------------------

def allowed_file(filename):
    return (
        "." in filename and 
        filename.rsplit(".", 1)[1].lower()in ALLOWED_EXTENSIONS)

# -------------------------------------------------------
# 2. Home Page
# -------------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html")

# -------------------------------------------------------
# 3. Upload Form
# -------------------------------------------------------
@app.route("/upload")
def upload_form():
    return render_template("upload.html")

# -------------------------------------------------------
# 4. Handle File Upload
# -------------------------------------------------------
@app.route("/upload", methods=["POST"])
def upload_file():
    if "resume" not in request.files:
        flash("No file field found in the request.","error")
        return redirect(url_for("upload_form"))

    file = request.files["resume"]
    if file.filename == "":
        flash("Please select a resume.","warning")
        return redirect(url_for("upload_form"))

    if not allowed_file(file.filename):
        flash("Only PDF, DOC and DOCX files are allowed.","error")
        return redirect(url_for("upload_form"))

    # Sanitize original filename
    original_filename = secure_filename(file.filename)
    if not original_filename:
        flash("Invalid filename.","error")
        return redirect(url_for("upload_form"))

    # Generate unique storage filename
    extension = original_filename.rsplit(".", 1)[1].lower()
    stored_filename = f"{uuid.uuid4().hex}.{extension}"

    # Save uploaded file
    file.save(os.path.join(app.config["UPLOAD_FOLDER"],stored_filename))

    return render_template("success.html",
        original_filename=original_filename,
        stored_filename=stored_filename
    )

# -------------------------------------------------------
# 5. Download Uploaded File
# -------------------------------------------------------
@app.route("/download/<filename>")
def download_file(filename):

    # Only accept generated UUID-style storage names.
    if not filename.endswith((".pdf", ".doc", ".docx")):
        abort(404)

    return send_from_directory(app.config["UPLOAD_FOLDER"],
        filename,as_attachment=True)

# -------------------------------------------------------
# 6. Delete Uploaded File
# -------------------------------------------------------
@app.route("/delete/<filename>", methods=["POST"])
def delete_file(filename):

    if not filename.endswith((".pdf", ".doc", ".docx")):
        abort(404)

    file_path = os.path.join(app.config["UPLOAD_FOLDER"],filename)
    if os.path.isfile(file_path):
        os.remove(file_path)
        flash("File deleted successfully.","success")
    else:
        flash("File not found.","error")
    return redirect(url_for("upload_form"))

# -------------------------------------------------------
# 7. File Size Error Handler
# -------------------------------------------------------
@app.errorhandler(413)
def file_too_large(error):
    flash("File is too large. Maximum allowed size is 5 MB.","error")
    return redirect(url_for("upload_form"))

# -------------------------------------------------------
# Main
# -------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("ITJobRadar - Resume Upload Portal")
    print("=" * 55)
    print("Open: http://127.0.0.1:5001/")

    app.run(host="127.0.0.1",port=5001,debug=True)