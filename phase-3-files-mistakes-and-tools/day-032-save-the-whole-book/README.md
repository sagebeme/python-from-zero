# Day 32: Save the Whole Book

## The brief

The members' book now has a dictionary for each member, inside one big dictionary with the names as keys. That doesn't fit in rows and columns, and turning it into lines of text and back is a lot of work. Mama Atieno has a second worry: "Last year the power went while I was writing. What happens to your book then?"

Today you save the whole dictionary in one go, and in a way that keeps the old book whole until the new one is ready.

## What you'll use

**JSON** is a way of writing lists and dictionaries as text. It looks almost like Python, and nearly every language can read it. You'll meet it again whenever programs talk over the internet (Day 59). This is `book.json`:

```json
{
  "Halima": {"phone": "0700000105", "savings": 9500},
  "Kevin": {"phone": "0700000104", "savings": 6000}
}
```

`json.load` reads it from an open file, and you get a normal dictionary. The numbers are numbers again:

```python
import json

with open("book.json", encoding="utf-8") as file:
    book = json.load(file)

print(book["Halima"]["savings"] + 500)
```

```output
10000
```

`json.dump` writes to an open file. `json.dumps`, with an `s` for "string", gives you the text instead:

```python
import json

book = {"Halima": {"savings": 9500, "loan": None, "active": True}}
print(json.dumps(book, indent=2))
```

```output
{
  "Halima": {
    "savings": 9500,
    "loan": null,
    "active": true
  }
}
```

- **`indent=2`** spreads it over lines, so that people can read it too.
- `None` becomes `null` and `True` becomes `true`. They come back as they were.
- **`ensure_ascii=False`** writes `é` as `é`. Without it you'd find `\u00e9` in the file. That's correct too, but hard to read.

**What JSON can't keep.** Sets and dates give a `TypeError`. Tuples come back as lists. And the keys of a dictionary always become text. That's what the kata is about.

### Saving safely

Remember that `"w"` empties the file first (Day 29). If the power goes at that moment, the old book is gone and the new one isn't there yet. The careful way takes three steps:

1. Write everything to a second file, `book.json.tmp`.
2. Close it.
3. Put it in the place of the old one with **`replace`**.

```python
from pathlib import Path

Path("letter.txt").write_text("old", encoding="utf-8")
second = Path("letter.txt.tmp")
second.write_text("new", encoding="utf-8")
second.replace("letter.txt")

print(Path("letter.txt").read_text(encoding="utf-8"))
print(second.exists())
```

```output
new
False
```

The computer does a `replace` as one step. Whenever the program stops, `book.json` is either the whole old book or the whole new one, never half of each. (Programs that must survive a power cut in that very second also call `os.fsync(file.fileno())` before closing, which waits until the disk really has the text. For the chama, `replace` is enough.)

## Predict first

```python
import json

rota = {1: "Atieno", 2: "Ouma"}
again = json.loads(json.dumps(rota))
print(again)
print(again == rota)
```

<details>
<summary>What it prints</summary>

```output
{'1': 'Atieno', '2': 'Ouma'}
False
```

`json.loads` reads from a text. The number `1` was a key, and keys in JSON are always text. After loading, `again[1]` gives a `KeyError`.

</details>

## Steps

1. `book.py`, `load_book(filename)`: return the saved dictionary. If there's no such file yet, return an empty one: the first time you use a program, nothing has been saved. `Path(filename).exists()` tells you (Day 30).
2. `save_book(filename, book)`: save it in the three steps above. The second file is called like the first, with `.tmp` at the end.
3. `record_payment(filename, name, amount)`: load, add the amount to the member's savings, save, and return the new savings. Use your first two functions.
4. Check your work:

   ```bash
   python course.py test 32
   ```

5. Try it: put `print(record_payment("book.json", "Halima", 500))` under your functions, and run the file twice. The number is higher the second time. Your program remembers.

## The kata: Numbers Again

`{1: "Atieno"}` comes back from JSON as `{"1": "Atieno"}`. In `kata.py`, `number_keys(book)` returns a **new** dictionary whose keys are numbers again. One line can do it (Day 27).

## When you're stuck

- **`json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)`**: the file is empty, or it isn't JSON.
- **`JSONDecodeError: Expecting property name enclosed in double quotes`**: someone changed the file by hand. JSON wants double quotes, and no comma after the last item.
- **`TypeError: Object of type set is not JSON serializable`**: JSON has no sets. Save a sorted list instead.
- **`TypeError: the JSON object must be str, bytes or bytearray, not TextIOWrapper`**: `loads` is for text, `load` is for an open file.
- **`PermissionError` on Windows**: the file is still open, in your `with` or in another program. Call `replace` after the `with`, not inside it.

## Check yourself

1. The program stops in the middle of writing `book.json.tmp`. What's lost?
2. Is saving safely the same as having a backup?
3. When is CSV better, and when JSON?

<details>
<summary>Answers</summary>

1. Only the newest change. `book.json` hasn't been touched.
2. No. If the laptop is stolen, both files are gone. A backup is a copy in another place.
3. CSV for one table that people open in a spreadsheet. JSON for things inside other things, and for numbers that should stay numbers.

</details>

## Sources

- [Python documentation: `json`](https://docs.python.org/3/library/json.html)
- [Python documentation: `Path.replace`](https://docs.python.org/3/library/pathlib.html#pathlib.Path.replace)
- [json.org: the format on one page](https://www.json.org/json-en.html)
