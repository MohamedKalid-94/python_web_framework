# Notes: SQLAlchemy

| Term | Meaning |
|---|---|
| ORM | Maps classes to tables |
| Model | A class for a table |
| Session | Tracks changes |
| `commit()` | Saves the changes |
| `db.select()` | Builds a query |
| `db.get_or_404()` | Fetch by primary key or return 404 |

`create_all()` does not change tables that already exist.

There are no `.sql` files here because the ORM generates the SQL.