# Day 30: Where Is That File?

## The brief

"It's on the computer," says Njeri. She means the December minutes. After some searching you find three files called `minutes.txt`, in three folders, and nobody knows which is the right one.

You'll give the papers a home: one folder for each year, one file for each month. For that your program has to find its way through folders.

## What you'll use

A **path** is the way to a file: the folders to go through, and then the file's name. `papers/2026/2026-12.txt` means: in the folder `papers`, in the folder `2026`, the file `2026-12.txt`.

- A **relative** path starts from the folder the program runs in. That folder is called the **current folder**. `minutes.txt` yesterday was a relative path.
- An **absolute** path starts from the very top, so it means the same file wherever you are: `/home/njeri/papers/box.txt` on Linux, `/Users/njeri/papers/box.txt` on a Mac, `C:\Users\njeri\papers\box.txt` on Windows.

When you type `python course.py run 30 where.py`, the current folder is Day 30's `starter`.

### pathlib

**`pathlib`** comes with Python. Its `Path` is a path that can answer questions. You join the parts with `/`:

```python
from pathlib import Path

december = Path("papers") / "2026" / "2026-12.txt"
print(december.name)
print(december.stem)
print(december.suffix)
print(december.parent.name)
print(december.exists())
```

```output
2026-12.txt
2026-12
.txt
2026
True
```

`stem` is the name without its ending, `suffix` is the ending, and `parent` is the folder it's in. Making a `Path` doesn't make a file. It's an address, and there may be no house at it.

| What you want | How |
|---|---|
| the current folder | `Path.cwd()` |
| is it there? a file? a folder? | `path.exists()`, `path.is_file()`, `path.is_dir()` |
| make a folder, and the ones above it | `path.mkdir(parents=True, exist_ok=True)` |
| write and read a whole text | `path.write_text(text, encoding="utf-8")`, `path.read_text(encoding="utf-8")` |
| the same folder, another name | `path.with_name("other.txt")` |
| what's in the folder | `path.iterdir()` |
| all `.txt` files, also in folders inside | `path.rglob("*.txt")` |

`exist_ok=True` means: don't complain if the folder is there already. `write_text` opens, writes and closes in one go, and like `"w"` it replaces what was there.

```python
from pathlib import Path

for path in sorted(Path("papers").rglob("2026*.txt")):
    print(path.name, "says:", path.read_text(encoding="utf-8").strip())
```

```output
2026-11.txt says: Halima asked for a loan.
2026-12.txt says: The box has KES 23,400.
```

The `*` stands for "anything". Files come in no fixed order, so sort them.

### On Windows

Windows puts `\` between folders, and in Python text `\` starts a special character. `"C:\new"` has a line end in it, because of `\n`. Use `/` in your programs. Python understands it on Windows too, and `Path` shows it the Windows way when you print it. If you paste a Windows path, put an `r` in front: `r"C:\Users\njeri"`. The `r` means "raw": leave every `\` as it is.

## Predict first

```python
from pathlib import Path

path = Path("papers") / "2030" / "plan.txt"
print(path.name)
print(path.exists())
print(path.parent.parent.exists())
```

<details>
<summary>What it prints</summary>

```output
plan.txt
False
True
```

The path has a name, but there's no such file. `parent` is `papers/2030`, which doesn't exist either. The parent of that is `papers`, and it does.

</details>

## Steps

1. `where.py`: print `I am in: ` and the name of the current folder. Then, for each of the four names, print whether it's a `folder`, a `file` or `missing`, like `papers: folder`.
2. `archive.py`, `minutes_path(base, year, month)`: return the path for one month. March 2027 in `papers` is `papers/2027/2027-03.txt`. The month always has two digits, so that sorting by name is sorting by date.
3. `save_minutes(base, year, month, text)`: make the folders if needed, write the file, and return its path. Use your first function.
4. `text_files(base)`: return the names of all `.txt` files under `base`, sorted.
5. Check your work:

   ```bash
   python course.py run 30 where.py
   python course.py test 30
   ```

## The kata: The Second Copy

Before you change a file, it's wise to keep a copy. In `kata.py`, `backup_path(path)` returns the path for it: `papers/box.txt` gives `papers/box-backup.txt`. The folder and the ending stay the same.

## When you're stuck

- **`FileNotFoundError`, but I can see the file**: print `Path.cwd()` and `path.absolute()`. Then you see where Python is really looking.
- **`FileNotFoundError` when I write a file**: Python makes files, but not the folders they go in. Call `mkdir` on `path.parent` first.
- **`FileExistsError`**: the folder is already there. Add `exist_ok=True`.
- **`TypeError: unsupported operand type(s) for /: 'str' and 'str'`**: at least one of the first two parts must be a `Path`. Write `Path(base) / "2026"`. A number must become text first: `str(year)`.
- **`text_files` gives long paths**: take `.name` of each one.

## Check yourself

1. Your program opens `"box.txt"`. On which computer, and in which folder, does it look?
2. Does `Path("papers/2031")` make a folder?
3. Why `2027-03.txt` and not `3-2027.txt`?

<details>
<summary>Answers</summary>

1. On the computer where the program runs, in the current folder. That isn't always the folder the program is saved in.
2. No. It's only an address. `mkdir` makes the folder.
3. Sorted by name, year-month-day is also sorted by date. With `3-2027`, all the Marches of all years would sit together.

</details>

## Sources

- [Python documentation: `pathlib`](https://docs.python.org/3/library/pathlib.html)
- [Python tutorial: reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
