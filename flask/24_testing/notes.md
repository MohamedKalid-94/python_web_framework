# Notes: Testing

| Item | Purpose |
|---|---|
| `app.test_client()` | Sends requests without a server |
| Fixture | Reusable test setup |
| `conftest.py` | Holds shared fixtures |
| `parametrize` | One test, many inputs |
| `TESTING=True` | Lets errors reach the test |

Tests must not depend on each other. Reset shared data in the fixture.