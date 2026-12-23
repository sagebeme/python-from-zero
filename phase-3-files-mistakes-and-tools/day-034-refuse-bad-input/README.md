# Day 34: Refuse Bad Input

## The brief

Somebody typed a loan of `-5000` for Kevin. The program took it, and now Kevin's debt is less than nothing. It took weeks before anyone noticed, and by then nobody knew where the mistake came from.

"A good treasurer says no at the door," says Mama Atieno, "not three months later." Yesterday you caught errors. Today you raise your own.

## What you'll use

**`raise`** stops the function at once and sends an exception to whoever called it:

```python
def fine(times_late):
    if times_late < 0:
        raise ValueError(f"times_late can't be {times_late}")
    return times_late * 50


print(fine(2))
print(fine(-1))
```

```output
100
ValueError: times_late can't be -1
```

Why not `return None`, or print a message? Because the caller can miss those. `None` wanders through the program until it breaks something far away. An exception can't be missed.

### Your own kinds of error

`ValueError` can come from anywhere. If you want to say "this is against *our* rules", make your own kind:

```python
class ChamaError(Exception):
    """Something the rules of the chama don't allow."""


class NotOpen(ChamaError):
    """The box is closed."""


try:
    raise NotOpen("The box opens at 2 pm.")
except ChamaError as error:
    print("Sorry:", error)
```

```output
Sorry: The box opens at 2 pm.
```

`class` makes a new kind of thing. Day 46 explains it. For now you need one pattern: the word `class`, a name, and in brackets the kind it belongs to. A docstring is enough for the inside.

`NotOpen` belongs to `ChamaError`, so `except ChamaError` catches it too, as "any fruit" also catches a mango. The caller chooses: catch one kind, or the whole family. A `TypeError` from a mistake in your code isn't in the family, so it isn't hidden.

### Check first, change later

A function that changes something should do all its checks **before** the first change. Then a refused loan leaves no trace.

### Passing it on

Sometimes you want to do something about an error *and* still let the caller know. A **`raise`** with nothing after it, inside an `except`, sends the same error on:

```python
def read_rate(text):
    try:
        return int(text)
    except ValueError:
        print("The rate in the settings is wrong.")
        raise


read_rate("ten")
```

```output
The rate in the settings is wrong.
ValueError: invalid literal for int() with base 10: 'ten'
```

## Predict first

```python
class ChamaError(Exception):
    """Against the rules."""


def pay(box, amount):
    box.append(amount)
    if amount < 1:
        raise ChamaError("too little")


box = [500]
try:
    pay(box, -200)
except ChamaError as error:
    print(error)
print(box)
```

<details>
<summary>What it prints</summary>

```output
too little
[500, -200]
```

The payment was refused, and it's in the box all the same. The check comes one line too late. An exception stops the function, but it doesn't undo what was already done.

</details>

## Steps

The rules for loans: a member may borrow up to three times their own savings, only one loan at a time, and it costs 10 percent of the amount, once.

1. `loans.py`: under `ChamaError`, make two more exceptions that belong to it: `UnknownMember` and `LoanRefused`.
2. `check_amount(amount)`: raise a `ChamaError` if the amount is less than 1. Put the amount in the message.
3. `borrow(savings, loans, name, amount)`: check everything, then write what's owed in `loans` and return it. The interest is `amount * 10 // 100`: whole shillings, rounded down.
4. `answer(savings, loans, name, amount)`: try it, and return a sentence for the member. Catch only `ChamaError`.
5. Check your work:

   ```bash
   python course.py test 34
   ```

A message should help the person who reads it. `Kevin can borrow up to KES 9,000` is better than `Invalid amount`.

## The kata: Note It and Pass It On

In `kata.py`, `read_count(text, problems)` returns the text as a number. If it isn't one, it puts the text at the end of the list `problems`, and then lets the same error go on.

## When you're stuck

- **`TypeError: exceptions must derive from BaseException`**: you raised a text. Write `raise ChamaError("...")`, not `raise "..."`.
- **`NameError: name 'LoanRefused' is not defined`**: the class must stand above the place where it's used, without indentation.
- **The test says "the loan was refused, but it's in the book"**: `loans[name] = ...` comes before one of the checks.
- **`KeyError: 'Brian'`**: you looked up the savings before checking that the name is there.
- **`RuntimeError: No active exception to reraise`**: a `raise` with nothing after it works only while an error is being handled, inside an `except`.

## Check yourself

1. What happens to the lines after a `raise`?
2. Why does `answer` catch `ChamaError` and not `Exception`?
3. When should a function raise an error, and when return `None`?

<details>
<summary>Answers</summary>

1. They don't run. The function ends there, as with `return`.
2. `Exception` catches nearly everything, also your own mistakes. A member would then read "Sorry: unsupported operand", and you'd never hear about it.
3. Raise when something is wrong. Return `None` when "nothing found" is a normal answer, and say so in the docstring.

</details>

## Sources

- [Python tutorial: raising exceptions](https://docs.python.org/3/tutorial/errors.html#raising-exceptions)
- [Python tutorial: user-defined exceptions](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions)
