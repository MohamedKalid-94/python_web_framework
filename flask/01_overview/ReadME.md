# Module 01: Flask Overview

A first Flask app with three routes.

## Setup (Git Bash on Windows)

Run these inside the `flask/` folder.

```bash
python -m venv venv
source venv/Scripts/activate
pip install flask
```

## Run

```bash
cd 01_overview
python app.py
```

## Expected output

| URL | Result |
|---|---|
| http://127.0.0.1:5000/ | "Hello, Flask!" heading |
| http://127.0.0.1:5000/about | One line about Flask |
| http://127.0.0.1:5000/tools | JSON with three keys |

Press `Ctrl + C` to stop the server.