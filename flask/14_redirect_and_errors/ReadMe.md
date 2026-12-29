# Module 14: Redirect and Errors

Move users between pages and handle failures cleanly.

## Run

```bash
cd 14_redirect_and_errors
python app.py
```

## Expected output

| URL | Result |
|---|---|
| `/old-home` | Redirects to `/` |
| `/user/1` | User: Asha |
| `/user/9` | 404, User not found |
| `/admin` | 403, Admins only |
| `/crash` | 500 page, traceback in the terminal |