# Day 51: Say What You Expect

## The brief

Njeri's program adds two fines, 50 and 100, and prints `KES 50100`. There's no red text. Python was asked to add two texts, so it put one behind the other, and everybody waited for a 150.

Nobody had said that a fine is a number. You knew it, and the program didn't. Today you write such things down, and a tool reads them and finds this kind of mistake before you run anything.

## What you'll use

### Type hints

You've met them in dataclasses (Day 48). Functions can have them too:

```python
def fines(late: int, name: str) -> str:
    return f"{name} pays KES {late * 50}"


print(fines(2, "Kevin"))
```

```output
Kevin pays KES 100
```

`late: int` says: this should be a whole number. `-> str` says: text comes back. These are **type hints**. A **type** is a kind of value.

| You write | It means |
|---|---|
| `int`, `float`, `str`, `bool` | one value of that kind |
| `list[str]` | a list of texts |
| `dict[str, int]` | a dictionary: the keys are texts, the values whole numbers |
| `tuple[str, int]` | a pair: a text and a whole number |
| `str \| None` | text, or `None`. Read the bar as "or" |
| `-> None` | the function returns nothing |

They fit inside each other: `list[tuple[str, int]]` is a list of pairs.

**Python doesn't check them.** To Python they're notes. `fines("2", "Kevin")` still runs, and gives nonsense. The checking is done by a separate program.

### mypy reads the hints

**mypy** goes through your code without running it, and looks for places where the hints don't fit:

```text
fix_me.py:14: error: Incompatible return value type (got "str", expected "int")  [return-value]
```

The file, the line, what it found, and in brackets the name of the check. With `--strict` it also complains about functions that have no hints.

Its best trick is `None`. A dictionary's `get` may return `None` (Day 22). mypy knows that, and doesn't let you use the answer as text until you've checked:

```python
phones = {"Kevin Mutua": "0700000104"}
phone = phones.get("Musa Hassan")
if phone is None:
    print("No phone number")
else:
    print(phone.replace("0", "+254", 1))
```

```output
No phone number
```

### Ruff reads the style

**Ruff** looks for other things: an `import` nobody uses, a name that doesn't exist, lines that are too long. A program like this is called a **linter**. You installed both on Day 38.

Run them in the course's folder. The command is the same on every system. Your terminal finishes the long names if you type the beginning and press `Tab`:

```bash
python -m mypy --strict phase-4-code-you-can-trust/day-051-say-what-you-expect/starter
python -m ruff check phase-4-code-you-can-trust/day-051-say-what-you-expect/starter
```

**A hint must be true.** `-> str` on a function that sometimes returns `None` is worse than no hint, because people believe it. And neither tool knows the rules of the chama. They find a text where a number should be. They don't find a 100 where a 50 should be. For that you have tests.

## Predict first

```python
def double(amount: int) -> int:
    return amount * 2


print(double(50))
print(double("50"))
```

<details>
<summary>What it prints</summary>

```output
100
5050
```

Python ignores the hint. A text times 2 is the text twice. mypy would have told you about the last line, without running it: an `int` was expected, and it got a `str`.

</details>

## Steps

1. `hints.py`: these functions work. Give every parameter and every result a hint. Read the docstrings: which one can return `None`? Which one returns nothing at all?
2. Run mypy, as above. It goes through all of today's files, so look for the lines about `hints.py`.
3. `fix_me.py`: run it first, and see the sum go wrong and the program crash. Then read what mypy and Ruff say about it. Mend all three things until it prints what's in its first lines:

   ```bash
   python course.py run 51 fix_me.py
   ```

4. Check your work. The tests run mypy and Ruff too, so they take a few seconds. Don't write `Any` or `# type: ignore`. They tell mypy to look away.

   ```bash
   python course.py test 51
   ```

## The kata: The Last Payment

In `kata.py`, write `last_payment(payments, name)`: the last amount somebody paid, or `None`. Write the hints **first**. They make you decide what goes in and what comes out before you think about how.

## When you're stuck

- **`No module named mypy`**: switch on your `.venv` (Day 38), then `pip install -r requirements-later.txt`.
- **`Function is missing a type annotation`**: "annotation" is the other word for hint. If it says `return type annotation`, the `->` is missing.
- **`Missing type arguments for generic type "dict"`**: a dictionary of what? Write `dict[str, str]`.
- **`Unsupported operand types for + ("str" and "None")`**: the value may be `None`. Handle that with `if ... is None:` before you use it.
- **`imported but unused`** (F401): Ruff found an `import` nobody needs. Delete the line.

## Check yourself

1. mypy finds nothing. Do you still need tests?
2. A function returns a member, or `None` if there's no such member. Someone writes the hint `-> Member`. Who gets hurt?
3. When do you write `-> None`?

<details>
<summary>Answers</summary>

1. Yes. mypy checks that the kinds of values fit. Whether late costs 50 or 100, only a test knows.
2. Everybody who calls it. mypy believes the hint, so it doesn't warn them, and one day the program crashes on `None`.
3. When a function returns nothing, like one that only prints.

</details>

## Sources

- [mypy: getting started](https://mypy.readthedocs.io/en/stable/getting_started.html)
- [mypy: type hints cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html)
- [Ruff: tutorial](https://docs.astral.sh/ruff/tutorial/)
- [Python documentation: `typing`](https://docs.python.org/3/library/typing.html)
