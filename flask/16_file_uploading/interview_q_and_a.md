# Interview Q&A: File Uploading

### 1. Why is `multipart/form-data` needed?
It is the form encoding that can carry file contents.

### 2. Why use `secure_filename()`?
It blocks names that try to escape the upload folder, such as
`../../app.py`.

### 3. How do you limit upload size?
With `MAX_CONTENT_LENGTH`; larger requests get 413.

### 4. Is checking the extension enough?
No. A file can be renamed, so inspect the content too.

### 5. Where should production uploads go?
Usually object storage, such as Amazon S3, not the app server's disk.