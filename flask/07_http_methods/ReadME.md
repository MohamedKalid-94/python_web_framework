# Module 07: HTTP Methods

Handle different actions on a URL.

## Run

```bash
cd 07_http_methods
python app.py
```

Open http://127.0.0.1:5000/login in the browser.

## Test the API (second Git Bash terminal)

```bash
curl -i http://127.0.0.1:5000/items

curl -i -X POST http://127.0.0.1:5000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "Pen"}'

curl -i -X DELETE http://127.0.0.1:5000/items/1
```

## Expected status codes

| Request | Status |
|---|---|
| GET `/items` | 200 |
| POST with a name | 201 |
| POST without a name | 400 |
| DELETE existing item | 204 |
| DELETE missing item | 404 |