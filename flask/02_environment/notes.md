# Notes: Flask Environment

| Term | Meaning |
|---|---|
| Virtual environment | Separate package folder for one project |
| pip | Python's package installer |
| requirements.txt | List of packages the project needs |
| Environment variable | A setting stored outside the code |
| Development server | Built-in server, for local use only |

## Why use a virtual environment?
Different projects can need different versions of the same package.

## Commands
| Command | Purpose |
|---|---|
| `python -m venv venv` | Create the environment |
| `source venv/Scripts/activate` | Activate it |
| `pip install -r requirements.txt` | Install listed packages |
| `deactivate` | Leave the environment |

Never commit `venv/` to Git.