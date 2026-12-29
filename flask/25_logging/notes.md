# Notes: Logging

| Level | Use |
|---|---|
| DEBUG | Detail while developing |
| INFO | Normal events |
| WARNING | Something unexpected |
| ERROR | An operation failed |
| CRITICAL | The app may not continue |

- A handler decides where logs go.
- A formatter decides how they look.
- Use `%s` arguments so messages are formatted only when needed.
- Never log passwords, tokens or personal data.