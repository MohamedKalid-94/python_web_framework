"""Module 16: upload and download files safely."""

from pathlib import Path
from uuid import uuid4

from flask import Flask, render_template, request, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = Path(__file__).parent / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)
ALLOWED_EXTENSIONS = {".txt", ".pdf", ".png", ".jpg"}

# Reject requests larger than 2 MB.
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024


def render_page(message="", status=200):
    """Show the form and the list of uploaded files."""
    files = sorted(path.name for path in UPLOAD_FOLDER.iterdir())
    page = render_template("index.html", message=message, files=files)
    return page, status


@app.get("/")
def home():
    """Show the upload page."""
    return render_page()


@app.post("/upload")
def upload():
    """Check the file, then save it."""
    file = request.files.get("file")

    if file is None or not file.filename:
        return render_page("Choose a file first.", 400)

    # Removes folder parts and unsafe characters from the name.
    safe_name = secure_filename(file.filename)

    if Path(safe_name).suffix.lower() not in ALLOWED_EXTENSIONS:
        return render_page("This file type is not allowed.", 400)

    # A random prefix stops one file overwriting another.
    saved_name = f"{uuid4().hex[:8]}_{safe_name}"
    file.save(UPLOAD_FOLDER / saved_name)

    return render_page(f"Uploaded {saved_name}")


@app.get("/files/<name>")
def download(name):
    """Send a saved file as a download."""
    return send_from_directory(UPLOAD_FOLDER, name, as_attachment=True)


@app.errorhandler(413)
def too_large(error):
    """Handle files over the size limit."""
    return render_page("File is larger than 2 MB.", 413)


if __name__ == "__main__":
    app.run(debug=True)