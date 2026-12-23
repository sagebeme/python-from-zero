# Day 57: All or Nothing

## The brief

At the last meeting the power went while Njeri was typing in the payments. Six were saved, and the others weren't. Nobody knew which six. It took an evening with Mama Atieno's paper book to find out.

"And what if it goes off again?" asks Mzee Ouma. Then the whole meeting should be saved, or none of it. Half a meeting is worse than nothing, because it looks finished.

## What you'll use

**Two tables, one question.** A payment has only a `member_id`. The name is in the other table. `JOIN` puts together the rows that belong together, and `ON` says how to tell:

```python
from contextlib import closing

from make_book import make_book

with closing(make_book()) as db:
    question = """
        SELECT members.name, payments.amount
        FROM payments JOIN members ON members.id = payments.member_id
        WHERE payments.kind = 'fine' AND payments.paid_on = '2026-11-14'
        ORDER BY members.name
    """
    print(db.execute(question).fetchall())
```

```output
[('Kevin Mutua', 50), ('Otieno Ochieng', 50)]
```

With two tables, write `table.column`, so everybody knows which one you mean.

A plain `JOIN` drops members who have no payment at all. **`LEFT JOIN`** keeps every row of the table on the left. Where nothing fits, the columns from the right are empty, which SQL calls `NULL` and Python shows as `None`:

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.executescript("""
        CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT);
        CREATE TABLE payments (member_id INTEGER, amount INTEGER);
        INSERT INTO members VALUES (1, 'Halima'), (2, 'Kevin');
        INSERT INTO payments VALUES (1, 500);
    """)
    question = "SELECT name, amount FROM members LEFT JOIN payments ON member_id = id"
    print(db.execute(question).fetchall())
```

```output
[('Halima', 500), ('Kevin', None)]
```

`coalesce(sum(amount), 0)` turns such a `NULL` into 0. To look for one, write `IS NULL`. `= NULL` is never true.

**A payment needs a real member.** In `schema.sql`, `REFERENCES members(id)` makes `member_id` a **foreign key**: a number that must exist in the other table. `CHECK (amount > 0)` is another rule, a **constraint**. SQLite has one surprise here: for old times' sake, it only checks foreign keys if you ask, on each new connection:

```sql
PRAGMA foreign_keys = ON
```

**All or nothing.** A **transaction** is a group of changes that belong together. `sqlite3` starts one by itself before your first `INSERT`. `commit()` saves the whole group, and `rollback()` throws the whole group away. If the power goes before the commit, SQLite throws it away the next time the file is opened.

`with db:` does this for you. It commits if the block ends well, and rolls back if an error comes out of it:

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE payments (amount INTEGER CHECK (amount > 0))")
    try:
        with db:
            db.execute("INSERT INTO payments VALUES (500)")
            db.execute("INSERT INTO payments VALUES (0)")
    except sqlite3.IntegrityError:
        print("Refused")
    print(db.execute("SELECT count(*) FROM payments").fetchone())
```

```output
Refused
(0,)
```

The 500 was fine, but it's gone too. That's the point.

## Predict first

The same again, with a small change. How many payments are there now?

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE payments (amount INTEGER CHECK (amount > 0))")
    for amount in [500, 0, 100]:
        try:
            with db:
                db.execute("INSERT INTO payments VALUES (?)", (amount,))
        except sqlite3.IntegrityError:
            print("Refused")
    print(db.execute("SELECT count(*) FROM payments").fetchone())
```

<details>
<summary>What it prints</summary>

```output
Refused
(2,)
```

Now `with db:` is inside the loop, so each payment is a transaction of its own. The 500 and the 100 are saved, and only the 0 is thrown away. Where you put `with db:` decides what belongs together.

</details>

## Steps

All in `meeting.py`:

1. `switch_on_rules(db)`: switch on the foreign keys for this connection.
2. `savings(db)`: every member's name and the total of their contributions, sorted by name, with 0 for a member who has none. Start from `members` and use `LEFT JOIN`. Put `kind = 'contribution'` in the `ON`, not in a `WHERE`. Group by `members.id`.
3. `add_payment(db, paid_on, payment)`: find the member's id by phone. If nobody has that number, raise a `ValueError` with the number in its message. Otherwise insert the payment. **Don't commit here.**
4. `record_meeting(db, paid_on, payments)`: call `add_payment` for each one, all inside one `with db:`. Return the total.
5. Check your work:

   ```bash
   python course.py test 57
   python course.py run 57 meeting.py
   ```

   The program records two meetings. The second has a wrong phone number in it, so Njeri's 500, which came before the mistake, mustn't be there either.

## The kata: Who Hasn't Paid?

In `kata.py`, `not_paid(db, paid_on)` returns the names of the members with no contribution on that day, sorted. The trick is a `LEFT JOIN`, and then keeping only the rows where nothing was found: `WHERE payments.id IS NULL`.

## When you're stuck

- **Members with 0 are missing**: you wrote `JOIN` instead of `LEFT JOIN`, or put `payments.kind = 'contribution'` in the `WHERE`. For a member without payments, `kind` is `NULL`, so the `WHERE` throws that row out again.
- **`FOREIGN KEY constraint failed`**: the rule works. That `member_id` doesn't exist.
- **The foreign keys stay off**: the `PRAGMA` does nothing in the middle of a transaction. Run it first, right after connecting.
- **Half of the meeting is saved**: there's a `commit()` in `add_payment`, or your `with db:` is inside the loop.
- **`TypeError: 'NoneType' object is not subscriptable`**: `fetchone()` found no row and returned `None`. Check for that before you take `[0]`.
- **`OperationalError: ambiguous column name: id`**: both tables have an `id`. Write `members.id`.

## Check yourself

1. Does `with db:` close the database?
2. Why does `add_payment` leave the commit to `record_meeting`?
3. The code already checks the phone number. Why have the foreign key as well?

<details>
<summary>Answers</summary>

1. No. It commits or rolls back. `closing` closes it (Day 55).
2. Only `record_meeting` knows when everything that belongs together is in. If the small function saved, there would be nothing left to take back.
3. Other programs, and other people with DB Browser, can write to the same file. The rule in the database holds for all of them, also on the day somebody forgets the check.

</details>

## Sources

- [SQLite: foreign keys](https://www.sqlite.org/foreignkeys.html)
- [SQLite: transactions](https://www.sqlite.org/lang_transaction.html)
- [Python documentation: the connection as a context manager](https://docs.python.org/3/library/sqlite3.html#how-to-use-the-connection-context-manager)
