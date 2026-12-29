# Module 06: URL Building

Generate URLs from function names using `url_for()`.

## Run

```bash
cd 06_url_building
python app.py
```

## Expected terminal output

```text
/
/user/Mohamed%20Kalid
/admin?page=2
http://localhost/admin
```

## In the browser

| URL | Result |
|---|---|
| `/login/admin` | Redirects to `/admin` |
| `/login/kalid` | Redirects to `/user/kalid` |