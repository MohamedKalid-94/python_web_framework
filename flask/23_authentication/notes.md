# Notes: Authentication

| Term | Meaning |
|---|---|
| Authentication | Who are you? |
| Authorization | What may you do? |
| Hashing | One-way transformation of a password |
| Flask-Login | Manages the logged-in user |
| `login_required` | Protects a route |

- Session login suits websites.
- Token login, such as JWT, is common for APIs.
- A real app also needs HTTPS and login rate limiting.