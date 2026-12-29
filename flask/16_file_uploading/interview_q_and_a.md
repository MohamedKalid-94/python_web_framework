
# Module 16: Flask File Uploading – Interview Questions

## Beginner Questions

### 1. How do you upload a file in Flask?

**Answer:** Create an HTML form using `method="POST"` and `enctype="multipart/form-data"`. Flask receives the file using `request.files`.

### 2. Why is multipart/form-data required?

**Answer:** It allows the browser to send files and form fields as separate parts of the request body.

### 3. What is request.files?

**Answer:** It is a Flask request collection containing uploaded files.

### 4. What is secure_filename()?

**Answer:** It sanitizes a client-provided filename so it can be used more safely as a filesystem name.

### 5. What is file.save()?

**Answer:** It saves the uploaded file to a specified filesystem path.

## Intermediate Questions

### 6. What is ALLOWED_EXTENSIONS?

**Answer:** It is an application-defined collection of permitted filename extensions used to restrict uploads.

### 7. How do you limit uploaded file size?

**Answer:** Configure `MAX_CONTENT_LENGTH` in Flask.

### 8. What happens when the request exceeds MAX_CONTENT_LENGTH?

**Answer:** Flask raises a `RequestEntityTooLarge` exception, normally resulting in HTTP 413.

### 9. What is FileStorage?

**Answer:** It is a Werkzeug object representing an uploaded file, exposing properties such as filename and content type, along with methods such as save().

### 10. How do you download an uploaded file?

**Answer:** Use `send_from_directory()` with the intended directory and filename.

## Advanced Questions

### 11. Does secure_filename() guarantee that an uploaded file is safe?

**Answer:** No. It sanitizes the filename but does not validate file contents or protect against malware.

### 12. Why should unique filenames be generated?

**Answer:** They help prevent filename collisions and accidental overwriting of existing files.

### 13. Is checking the file extension sufficient?

**Answer:** No. Applications should also validate file content and use appropriate security controls.

### 14. Where should sensitive uploaded files be stored?

**Answer:** Prefer private storage outside publicly served directories, with access controlled by the application.

### 15. What security risks are associated with file uploading?

**Answer:** Risks include malicious files, path manipulation, oversized uploads, unauthorized access, filename collisions, and unsafe file processing.
