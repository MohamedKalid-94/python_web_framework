# Notes: File Uploading

| Item | Purpose |
|---|---|
| `enctype="multipart/form-data"` | Required to send files |
| `request.files` | Uploaded files |
| `secure_filename()` | Cleans the filename |
| `file.save()` | Writes the file to disk |
| `MAX_CONTENT_LENGTH` | Limits request size |
| `send_from_directory()` | Sends a file safely from a folder |

An extension check does not prove what a file contains. Real apps also
check the content and require login.