# Module 04: Flask Routing

Map URLs to Python functions.

## Run

```bash
cd 04_routing
python app.py
```

## Expected output

| URL | Result |
|---|---|
| `/` | Home |
| `/help` and `/support` | Same help page |
| `/projects` | Redirects to `/projects/` |
| `/about` | About me |
| `/about/` | 404 Not Found |