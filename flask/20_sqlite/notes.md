# Notes: SQLite in Flask

| Item | Purpose |
|---|---|
| `sqlite3.connect()` | Open the database |
| `sqlite3.Row` | Read columns by name |
| `?` placeholder | Pass values safely |
| `g` | Keep the connection for one request |
| `teardown_appcontext` | Run cleanup afterwards |

Never build SQL by joining user input into the string.

`with db:` manages the transaction. It does not close the connection.