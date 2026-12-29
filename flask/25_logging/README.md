# Module 25: Logging

Track requests, warnings and errors.

## Run

```bash
cd 25_logging
python app.py
```

Show debug messages:

```bash
LOG_LEVEL=DEBUG python app.py
```

## Expected output

| URL | Log |
|---|---|
| `/` | INFO request line |
| `/divide/5/0` | WARNING, then INFO with 400 |
| `/crash` | ERROR with traceback, then INFO with 500 |

Logs are also saved in `logs/app.log`. Add `logs/` to `.gitignore`.