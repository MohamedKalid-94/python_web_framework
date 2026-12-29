# Module 17: Flask Extensions

Add features with a package and with your own extension.

## Run

Activate `venv` inside `flask/`, then:

```bash
pip install flask-cors
pip freeze > requirements.txt
cd 17_extensions
python app.py
```

## Test (second terminal)

```bash
curl -i -H "Origin: http://localhost:3000" \
  http://127.0.0.1:5000/api/hello
```

## Expected output

JSON with a message, plus these headers:

- `Access-Control-Allow-Origin: http://localhost:3000`
- `X-Response-Time: ... ms`