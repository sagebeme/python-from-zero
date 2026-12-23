# Day 55: A Database in One File

## The brief

Njeri keeps the members in a JSON file (Day 32). Last week she had it open on two windows, saved both, and the second save wiped out the first. Two members were gone, and one phone number was in there twice.

A file does whatever you tell it, even when it's wrong. A **database** is a program that looks after your data: it keeps it on disk, finds things quickly, and refuses what breaks its rules. Today Umoja's book moves into one.

## What you'll use

**SQLite** is a small database that keeps everything in one file. It's inside most phones and browsers, and it comes with Python as the module `sqlite3`. There's nothing to install.

A database holds **tables**. A table has named **columns**, and one **row** for each thing, like a sheet of paper with lines. You talk to it in **SQL**, a language of its own. You write the SQL as text and hand it over with `execute`:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT NOT NULL UNIQUE)")
db.execute("INSERT INTO members (name, phone) VALUES (?, ?)", ("Halima Yusuf", "0700000105"))
db.commit()
print(db.execute("SELECT id, name FROM members").fetchall())
db.close()
```

```output
[(1, 'Halima Yusuf')]
```

Line by line:

- **`connect`** opens the database file, and makes it if it isn't there. `":memory:"` means no file at all: good for trying things out.
- **`CREATE TABLE`** describes the table. `TEXT` and `INTEGER` say what goes in a column. `NOT NULL` means it can't be left empty. `UNIQUE` means no two rows may have the same one.
- **`INTEGER PRIMARY KEY`** makes `id` the row's own number. You leave it out, and SQLite picks the next one. Two people can share a name. They never share an id.
- **`INSERT`** adds a row. Each `?` is a gap, and the tuple after it fills the gaps in order. Always do it this way. Tomorrow you'll see what happens to people who don't.
- **`SELECT`** asks for columns. `fetchall()` gives a list with a tuple for each row.
- **`commit`** saves. Until then, your changes can still be thrown away, and no other program sees them.

**The rules work by themselves.** Nobody has to remember them:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT NOT NULL UNIQUE)")
db.execute("INSERT INTO members (name, phone) VALUES (?, ?)", ("Halima Yusuf", "0700000105"))
try:
    db.execute("INSERT INTO members (name, phone) VALUES (?, ?)", ("Kevin Mutua", "0700000105"))
except sqlite3.IntegrityError as error:
    print(error)
db.close()
```

```output
UNIQUE constraint failed: members.phone
```

**Close it yourself.** `with open(...)` closes a file. `with sqlite3.connect(...)` does **not** close the database, it only commits (Day 57). Use `closing` from `contextlib`, which calls `close()` at the end of the `with`, also after an error:

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    print(db.execute("SELECT 2 + 3").fetchone())
```

```output
(5,)
```

`fetchone()` gives one row. A row is always a tuple, even with one thing in it.

## Predict first

The first program adds Halima and closes. The second one opens the same file. What does it print?

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect("try.db")) as db:
    db.execute("CREATE TABLE members (name TEXT)")
    db.execute("INSERT INTO members (name) VALUES (?)", ("Halima",))

with closing(sqlite3.connect("try.db")) as db:
    print(db.execute("SELECT name FROM members").fetchall())
```

<details>
<summary>What it prints</summary>

```output
[]
```

The table is there, but Halima isn't. There was no `commit()`, so closing threw the new row away. There was no error either, which is why this one is hard to find.

</details>

## Steps

Look at `schema.sql` first. A database's **schema** is the description of its tables. There are two: `members`, and `payments`, which you'll use from tomorrow. `IF NOT EXISTS` means the file can be run again without harm.

1. `book.py`, `make_tables(db)`: read `schema.sql` and run it. It holds more than one SQL command, so use `db.executescript(text)` instead of `execute`.
2. `add_member(db, name, phone)`: insert one member, commit, and return the new id. `execute` gives back a **cursor**, and its `lastrowid` is that id.
3. `all_members(db)`: return all rows as `(id, name, phone)`. Add `ORDER BY id`: without it, a database may answer in any order.
4. `import_members(db, path)`: read the CSV file (Day 31) and insert everybody. `db.executemany(sql, list_of_tuples)` runs one `INSERT` for each tuple. Commit **once**, at the end.
5. Check your work, then run the program twice. The second time, the members are already there:

   ```bash
   python course.py test 55
   python course.py run 55 book.py
   ```

The program makes `umoja.db` in your `starter` folder. To begin again, delete that file. It isn't text, so your editor can't show it. The free program [DB Browser for SQLite](https://sqlitebrowser.org/) can.

## The kata: The Shopping List

In `kata.py`, `shopping_list(items)` gets a list of tuples such as `("Tea", 180)`. Make a database in memory with a table `shopping`, columns `item` and `price`, neither of them ever empty. Put the items in, and return the **open** connection. This time you write the `CREATE TABLE` yourself.

## When you're stuck

- **`OperationalError: no such table: members`**: the tables weren't made, or you've opened a different file. `connect` with a mistyped name makes a new, empty database without a word.
- **`ProgrammingError: Incorrect number of bindings supplied`**: the number of `?` and of values differ. With one value, the tuple needs its comma: `(name,)`. Without it, `"Halima"` counts as six values.
- **`ProgrammingError: You can only execute one statement at a time`**: use `executescript` for `schema.sql`.
- **`OperationalError: database is locked`**: another program is in the middle of a change. Close DB Browser, or the other terminal.
- **It worked, and now it's gone**: `commit` is missing.

## Check yourself

1. Why does a member need an `id` when they already have a name?
2. You insert a member, print all members, and see them. Are they saved?
3. The phone column is `TEXT`, although a phone number is made of digits. Why?

<details>
<summary>Answers</summary>

1. Names change, and two people can have the same one. The id stays, so other tables can point at it.
2. Not yet. Your own connection sees its own changes at once. Only `commit` saves them for good.
3. A number has no zero in front: `0700000105` would become `700000105`. And nobody adds up phone numbers.

</details>

## Sources

- [Python documentation: `sqlite3`](https://docs.python.org/3/library/sqlite3.html)
- [SQLite: `CREATE TABLE`](https://www.sqlite.org/lang_createtable.html)
- [SQLite: when to use it](https://www.sqlite.org/whentouse.html)
- [Database Management Systems](https://github.com/sagebeme/Database-Management-Systems), a longer course about databases, for when you want more than these three days
