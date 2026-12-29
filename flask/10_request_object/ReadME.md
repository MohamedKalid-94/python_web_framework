# Module 10: Request Object

Read the data a client sends.

## Run

```bash
cd 10_request_object
python app.py
```

## Test (second Git Bash terminal)

```bash
curl http://127.0.0.1:5000/info

curl "http://127.0.0.1:5000/search?q=flask&page=2&tag=web&tag=api"

curl -X POST http://127.0.0.1:5000/form -d "name=Kalid"

curl -X POST http://127.0.0.1:5000/json \
  -H "Content-Type: application/json" \
  -d '{"topic": "flask"}'
```

## Expected output

| Request | Result |
|---|---|
| `/info` | Method, path, IP and client name |
| `/search` | query "flask", page 2, two tags |
| `/form` | name "Kalid" |
| `/json` | The JSON you sent, under `received` |