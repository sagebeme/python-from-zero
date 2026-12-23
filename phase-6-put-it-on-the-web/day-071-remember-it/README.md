# Day 71: Remember It

## The brief

The electricity went out during the meeting. The laptop came back, the app started again, and Juma Ali was gone. He'd been in a list in the program's memory, and memory forgets.

You know the cure: a database (Day 55). What's new is that a website has many visitors at the same moment, and each of them needs to talk to it without getting in the others' way.

## What you'll use

### One connection for each request

A connection to the database is like a phone line. If Halima and Kevin share one, Kevin's half-finished work can be saved by Halima's `commit`. So each request gets its own: open it, use it, close it. Also when something goes wrong in the middle.

You could write that in every route. Better: write it once, and let the routes *ask* for it. That's called a **dependency**: something a route needs, and FastAPI brings.

```python
from collections.abc import Iterator


def lend_a_book() -> Iterator[str]:
    print("take it from the shelf")
    try:
        yield "the book"
    finally:
        print("put it back")


for book in lend_a_book():
    print(f"reading {book}")
```

```output
take it from the shelf
reading the book
put it back
```

You know this shape from Days 52 and 53. Everything before `yield` happens before the route runs. What you `yield` is what the route gets. What's in `finally` happens afterwards, whatever happened in between.

A route asks for it with `Depends`:

```python
import sqlite3
from typing import Annotated

import database
from fastapi import Depends, FastAPI

app = FastAPI()
Database = Annotated[sqlite3.Connection, Depends(database.get_db)]


@app.get("/count")
def count(db: Database) -> dict[str, int]:
    return {"members": db.execute("SELECT COUNT(*) FROM members").fetchone()[0]}
```

`Depends(database.get_db)` has no brackets after `get_db`. You hand over the function itself, and FastAPI calls it for each request. The line `Database = ...` gives the long type a short name, so that every route can use it.

### Three lines in `connect`

Look at `connect` in `database.py`:

- `check_same_thread=False`: FastAPI does several things at once by using **threads**, which are like several workers in one program. It may open a connection with one worker and use it with the next. `sqlite3` normally forbids that. It's safe here, because one request never uses its connection from two workers *at the same time*.
- `row_factory = sqlite3.Row`: a row can be read by name, `row["name"]`, and in a template as `member.name`.
- `PRAGMA foreign_keys = ON`: SQLite only checks foreign keys (Day 57) when you ask, for each connection again.

### Where is the file?

`create_if_missing` makes `umoja.db` from two files: `schema.sql` has the tables of Phase 5, and `sample.sql` has made-up members and payments. The database itself is never saved in Git (Day 39). It holds people's data, and it changes all the time. Want to start again? Stop the app and delete `umoja.db`.

### Let the database say no

Yesterday you looked in the list whether a phone number was taken. With two visitors at once, both can look, both see nothing, and both add it. The database can't be fooled like that: `phone` is `UNIQUE`, so the second `INSERT` fails with an `IntegrityError`. Don't ask first. Try it, and catch the no.

## Predict first

Kevin has paid 500, 500 and a fine of 50. Juma is new, and has paid nothing. How many rows does this give, and what's in them?

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE members (id INTEGER, name TEXT)")
db.execute("CREATE TABLE payments (member_id INTEGER, amount INTEGER, kind TEXT)")
db.execute("INSERT INTO members VALUES (4, 'Kevin'), (13, 'Juma')")
db.execute("INSERT INTO payments VALUES (4, 500, 'contribution'), (4, 500, 'contribution'), (4, 50, 'fine')")
query = """
    SELECT name, SUM(amount) FROM members LEFT JOIN payments ON member_id = id AND kind = 'contribution'
    GROUP BY id
"""
print(db.execute(query).fetchall())
db.close()
```

<details>
<summary>What it prints</summary>

```output
[('Kevin', 1000), ('Juma', None)]
```

`LEFT JOIN` keeps every member, also one without payments (Day 57). The sum of nothing is `NULL`, which is `None` in Python. `COALESCE(SUM(amount), 0)` makes it a 0. If `kind = 'contribution'` stood in a `WHERE`, Juma would be missing: his row has no kind.

</details>

## Steps

1. `database.py`, `get_db()`: connect to `DATABASE`, `yield` the connection, and close it in a `finally`. Start the app: the home page works as soon as step 2 is done too.
2. `database.py`, `all_members`, `find_member` and `payments_of`: three `SELECT`s. The docstrings say what each returns. Use `?` for every value (Day 56).
3. `app.py`, `GET /members/{member_id}`: show `member.html` with `member` and `payments`. No such member: the usual 404.
4. `database.py`, `add_member`: insert the member, and commit. `with db:` does that for you (Day 57). Then finish `POST /join` in `app.py`: save, redirect, and turn an `sqlite3.IntegrityError` into a kind message.
5. Check your work. Then add Juma, stop the app, start it again, and see that he's still there:

   ```bash
   python course.py test 71
   python course.py serve 71
   ```

## The kata: Who Missed It?

In `kata.py`, `who_missed(db, meeting)` returns the names of the members without a contribution on that day, from A to Z. A fine on that day isn't a contribution. One way: `WHERE id NOT IN (SELECT ...)`, a question inside a question.

## When you're stuck

- **`TypeError: 'NoneType' object is not an iterator`** or **`'NoneType' object has no attribute 'execute'`**: `get_db` has no `yield`, so the route gets nothing.
- **`sqlite3.OperationalError: no such table: members`**: there's an empty `umoja.db` from an earlier try. Stop the app, delete it, and start again.
- **`sqlite3.ProgrammingError: Incorrect number of bindings supplied`**: one value still needs a tuple: `(member_id,)`, with the comma.
- **`Depends` gives a function instead of a connection**: write `Depends(database.get_db)`, without `()` after `get_db`, and inside `Annotated`.
- **The new member is there, and gone after a restart**: the `INSERT` was never committed.

## Check yourself

1. The route crashes halfway. Is the connection closed?
2. Why not open one connection when the app starts, and use it for everybody?
3. `find_mistakes` no longer gets the list of taken numbers. Who checks that now?

<details>
<summary>Answers</summary>

1. Yes. The error passes through the `yield`, and `finally` runs in any case.
2. Then all visitors share one transaction. One visitor's `commit` saves another's half-finished work, and one visitor's rollback throws it away.
3. The database, with `UNIQUE`. It's the only one who can check and save in one move.

</details>

## Sources

- [FastAPI: dependencies with yield](https://fastapi.tiangolo.com/tutorial/dependencies/dependencies-with-yield/)
- [Python documentation: `sqlite3`](https://docs.python.org/3/library/sqlite3.html)
