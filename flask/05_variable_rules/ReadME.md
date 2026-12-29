# Module 05: Variable Rules

Capture parts of a URL and pass them to a function.

## Run

```bash
cd 05_variable_rules
python app.py
```

## Expected output

| URL | Result |
|---|---|
| `/user/kalid` | Hello, kalid! |
| `/post/10` | Post number 10 |
| `/post/abc` | 404 Not Found |
| `/price/99.5` | Price: 99.50 |
| `/price/99` | 404 Not Found |
| `/files/docs/a.txt` | File: docs/a.txt |
| `/order/123e4567-e89b-12d3-a456-426614174000` | Order: the same ID |