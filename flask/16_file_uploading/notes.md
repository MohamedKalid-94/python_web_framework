
# Flask File Uploading – Notes

## 1. What is file uploading?

File uploading allows users to send files from their computers to a web application.

Examples:

- Resume uploads
- Profile picture uploads
- Document uploads
- Product image uploads
- PDF reports

In ITJobRadar, candidates may upload resumes when applying for jobs.

## 2. HTML file upload form

To upload a file, the HTML form must use:

`enctype="multipart/form-data"`

Example:

```html
<form action="/upload" method="POST"
      enctype="multipart/form-data">

    <input type="file" name="resume">

    <button type="submit">Upload</button>

</form>
```

Important:

- `method="POST"` sends the file in the request body.
- `enctype="multipart/form-data"` enables file upload encoding.
- `type="file"` creates the file selection field.
- `name="resume"` identifies the uploaded file field.

## 3. Import required functions

```python
from flask import Flask, request
```

For secure filenames:

```python
from werkzeug.utils import secure_filename
```

## 4. Access uploaded files

Use:

```python
request.files
```

Example:

```python
file = request.files.get("resume")
```

The returned object is generally a Werkzeug `FileStorage` instance.

## 5. Check whether a file was selected

```python
file = request.files.get("resume")

if not file or file.filename == "":
    return "No file selected", 400
```

A missing file field and a field with an empty filename should be handled.

## 6. Secure filename

Use `secure_filename()` to sanitize a client-provided filename before using it as a filesystem name.

```python
from werkzeug.utils import secure_filename

filename = secure_filename(file.filename)
```

Example:

```text
Original: ../../my_resume.pdf

Secured: my_resume.pdf
```

Important: `secure_filename()` does not guarantee a unique filename or prove that a file is safe.

## 7. Save uploaded files

```python
file.save("uploads/resume.pdf")
```

A better approach:

```python
filename = secure_filename(file.filename)

file.save(
    os.path.join(app.config["UPLOAD_FOLDER"], filename)
)
```

## 8. Allow specific extensions

```python
ALLOWED_EXTENSIONS = {
    "pdf",
    "doc",
    "docx"
}
```

Helper function:

```python
def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )
```

Then:

```python
if not allowed_file(file.filename):
    return "File type not allowed", 400
```

Important: Checking the filename extension alone does not verify the actual file content or file safety.

## 9. Set maximum file size

Flask supports:

```python
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
```

This limits the entire request body to approximately 5 MB.

If the request exceeds the configured limit, Flask raises a `RequestEntityTooLarge` exception, which normally produces HTTP 413.

## 10. Complete file upload example

```python
@app.route("/upload", methods=["POST"])
def upload():

    file = request.files.get("resume")

    if not file or file.filename == "":
        return "No file selected", 400

    if not allowed_file(file.filename):
        return "Invalid file type", 400

    filename = secure_filename(file.filename)

    file.save(
        os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )
    )

    return "File uploaded successfully"
```

## 11. Download uploaded files

Use `send_from_directory()`.

```python
from flask import send_from_directory

@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )
```

Use a trusted filename or file identifier from your application rather than accepting arbitrary filesystem paths.

## 12. Delete uploaded files

```python
import os

file_path = os.path.join(
    app.config["UPLOAD_FOLDER"],
    filename
)

if os.path.exists(file_path):
    os.remove(file_path)
```

Validate the filename and ensure it belongs to the intended upload directory before deleting.

## 13. Important file upload security practices

1. Allow only required file types.
2. Set file size limits.
3. Sanitize filenames.
4. Generate unique stored filenames.
5. Validate file contents, not just extensions.
6. Never trust client-provided MIME types alone.
7. Store sensitive uploads outside publicly accessible directories.
8. Check user authorization before download or deletion.
9. Consider malware scanning for untrusted documents.
10. Avoid executing uploaded files.
