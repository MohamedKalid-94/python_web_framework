# Module 16: File Uploading

Accept files, check them and offer downloads.

## Run

```bash
cd 16_file_uploading
python app.py
```

## Expected output

| Action | Result |
|---|---|
| Upload a `.txt` file | Listed as a download link |
| Upload a `.exe` file | "This file type is not allowed." |
| Upload over 2 MB | Rejected with 413 |

The development server may reset the connection on a large file instead
of showing your message.

Add `uploads/` to `.gitignore`.