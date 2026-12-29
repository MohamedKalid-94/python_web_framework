# Module 02: Flask Environment

Set up an isolated environment and verify it.

## Setup (Git Bash on Windows)

Run inside the `flask/` folder.

```bash
python -m venv venv
source venv/Scripts/activate
pip install flask
pip freeze > requirements.txt
```

On Linux or macOS, activate with `source venv/bin/activate`.

## Run

```bash
cd 02_environment
python check_env.py
python app.py
```

Other ways to run:

```bash
PORT=8000 FLASK_DEBUG=1 python app.py
flask --app app run --debug --port 8000
```

## Expected output

`check_env.py` shows `Virtual env    : True` and the package versions.
The home page shows "Environment is ready!".