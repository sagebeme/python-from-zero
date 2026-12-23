# Day 56: Ask It Questions

## The brief

"How much came in for welfare since October? Who pays the most fines?" Mama Atieno asks questions like these at every meeting. With lists and dictionaries, each one costs you a loop.

A database answers them in one sentence, if you know how to ask. Njeri has already started. She wrote a small search for phone numbers and showed it to the group. Halima typed something odd into it, and got everybody's number. Today you ask questions, and you close that hole.

## What you'll use

`make_book.py` is ready to use. `make_book()` gives you an open database in memory with the 12 members, and their payments from October to December 2026.

A question in SQL has parts, always in this order. You use only the ones you need:

| Part | What it does |
|---|---|
| `SELECT columns FROM table` | which columns, from where |
| `WHERE condition` | keep only the rows where this is true |
| `GROUP BY column` | make one group for each different value |
| `ORDER BY column` | sort. Add `DESC` for the biggest first |
| `LIMIT number` | stop after this many rows |

```python
from contextlib import closing

from make_book import make_book

with closing(make_book()) as db:
    question = "SELECT member_id, paid_on, amount FROM payments WHERE kind = 'fine' ORDER BY paid_on, member_id LIMIT 3"
    for row in db.execute(question):
        print(row)
```

```output
(4, '2026-10-10', 50)
(7, '2026-10-10', 50)
(4, '2026-11-14', 50)
```

SQL uses one `=` to compare, and puts text between **single** quotes. You can loop over the answer directly, without `fetchall()`.

**Groups.** `sum`, `count`, `max`, `min` and `avg` turn many rows into one number. With `GROUP BY`, you get one number for each group:

```python
from contextlib import closing

from make_book import make_book

with closing(make_book()) as db:
    print(db.execute("SELECT count(*), sum(amount) FROM payments").fetchone())
    print(db.execute("SELECT kind, sum(amount) FROM payments GROUP BY kind ORDER BY kind").fetchall())
```

```output
(78, 21450)
[('contribution', 17500), ('fine', 450), ('welfare', 3500)]
```

`WHERE` chooses rows **before** they're grouped. To choose groups **afterwards**, use `HAVING`: `GROUP BY member_id HAVING count(*) >= 2`.

**Never build SQL out of text from outside.** Njeri's search puts the name into the SQL with an f-string. See what the database receives when somebody types `x' OR '1'='1`:

```python
name = "x' OR '1'='1"
print(f"SELECT name, phone FROM members WHERE name = '{name}'")
```

```output
SELECT name, phone FROM members WHERE name = 'x' OR '1'='1'
```

The quote in the text closed Njeri's quote, and the rest became part of the question. `'1'='1'` is true for every row, so every member comes back. This is called **SQL injection**. It's one of the oldest ways to steal data from websites, and it still works wherever somebody builds SQL like this.

The cure is the `?` from yesterday, a **placeholder**. The SQL and the values travel separately. Whatever is in the value stays a value: the database looks for a person who's really called `x' OR '1'='1`, and finds nobody.

You're trying this on your own computer, on made-up data. Trying it on somebody else's website without permission is a crime in Kenya and in most other countries.

## Predict first

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE payments (name TEXT, amount INTEGER)")
    rows = [("Halima", 500), ("Kevin", 50), ("Kevin", 500), ("Halima", 100)]
    db.executemany("INSERT INTO payments VALUES (?, ?)", rows)
    question = "SELECT name, count(*) FROM payments WHERE amount > 60 GROUP BY name ORDER BY name"
    print(db.execute(question).fetchall())
```

<details>
<summary>What it prints</summary>

```output
[('Halima', 2), ('Kevin', 1)]
```

`WHERE` works first and drops Kevin's 50. Then the three rows that are left are grouped and counted.

</details>

## Steps

1. `questions.py`, `payments_of(db, member_id)`: this member's `paid_on`, `kind`, `amount`, sorted by date and then by kind. `ORDER BY` takes two columns with a comma between them.
2. `biggest(db, kind, limit)`: the biggest payments of one kind. `LIMIT` can have a `?` too.
3. `total_by_kind(db, start, end)`: a dictionary such as `{"fine": 450}`. `paid_on BETWEEN ? AND ?` includes both ends. It works on text because dates written `YYYY-MM-DD` sort in the right order (Day 36).
4. `fix_me.py`: run it and read what the three searches give. One of them breaks on an honest name with an apostrophe, `Ng'ang'a`. One gives everything away. Mend `find_phone` with a placeholder: both problems go at once.
5. Check your work:

   ```bash
   python course.py run 56 fix_me.py
   python course.py run 56 questions.py
   python course.py test 56
   ```

## The kata: Often Late

In `kata.py`, `often_fined(db, times)` returns `(member_id, number of fines)` for everybody with at least `times` fines. The most fined comes first, and when two are equal, the lower `member_id`. You need every part of the table above except `LIMIT`, plus `HAVING`.

## When you're stuck

- **`OperationalError: near "...": syntax error`**: the SQL has a mistake at that spot or right before it. Often the parts are in the wrong order, or there's no space where two pieces of text were joined: `"... payments" "WHERE ..."` becomes `paymentsWHERE`.
- **`OperationalError: no such column: fine`**: text needs single quotes in SQL, `'fine'`. Without them, SQL thinks it's a column.
- **`Incorrect number of bindings supplied`**: one value still needs a comma: `(member_id,)`.
- **The placeholder finds nothing**: don't put quotes around it. `'?'` is the text of a question mark. Write `name = ?`.
- **I want `ORDER BY ?`**: a placeholder can only stand for a value, never for a column or a table. Choose the column with an `if`, from a list you wrote yourself.

## Check yourself

1. What's the difference between `WHERE` and `HAVING`?
2. Would it be enough to forbid the word `OR` in names?
3. Two members paid the same amount, and you only sort by amount. Who comes first?

<details>
<summary>Answers</summary>

1. `WHERE` chooses rows before grouping. `HAVING` chooses groups after it.
2. No. There are countless other tricks, and `Victor` has an "or" in it too. Don't search for bad text. Keep the values out of the SQL, with placeholders.
3. Nobody can say. The order of equal rows isn't promised. If it matters, sort by a second column as well.

</details>

## Sources

- [SQLite: `SELECT`](https://www.sqlite.org/lang_select.html)
- [Python documentation: placeholders in `sqlite3`](https://docs.python.org/3/library/sqlite3.html#sqlite3-placeholders)
- [OWASP: SQL injection](https://owasp.org/www-community/attacks/SQL_Injection)
