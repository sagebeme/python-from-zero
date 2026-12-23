# Day 42: Project: The Statement Reader

## The brief

It's the evening after the meeting. Mama Atieno has a file with all the messages from her phone. Some came twice, because the network was slow. Some aren't payments at all. And one is odd: it has the same code as Kevin's payment, but with ten times the money.

"I don't mind if the computer isn't sure," she says. "But then it must tell me, and not guess."

That's your project: messages in, report out, and everything doubtful set aside for a person to look at.

## What you'll use

Nothing new, but everything from Phase 3: files and CSV (Days 29 and 31), your own exceptions (Day 34), modules (Day 35), dates (Day 36), a command with options (Day 40) and a pattern (Day 41). There are three files, each with one job:

```text
statement.py    the command: reads the arguments, calls the others, prints
reader.py       messages in, payments out. Knows what a message looks like
report.py       payments in, totals and files out. Knows nothing about messages
```

If M-Pesa changes its messages next year, only `reader.py` changes.

### One new detail

In `reader.py`, `strptime` raises a `ValueError` for an impossible date. You want your own kind of error. **`raise ... from error`** makes the new one and remembers the old one, so that a programmer can still see both:

```python
class BadMessage(Exception):
    """This text can't be used."""


def read_number(text):
    try:
        return int(text)
    except ValueError as error:
        raise BadMessage("not a number") from error


try:
    read_number("many")
except BadMessage as error:
    print("Set aside:", error)
```

```output
Set aside: not a number
```

### The rules

Write down what must never happen before you write code. For this program:

1. A payment is never counted twice. The **code** tells you: every payment has its own.
2. No line disappears without a word. It's a payment, a counted repeat, or it's in `rejected.txt` with a reason. Only empty lines are skipped.
3. If a code comes again with other details, the first one stays, and the second is set aside. The program doesn't decide who's right.

## Predict first

The same code comes twice. What does this print?

```python
payments = {}
for code, amount in [("TLC3", 500), ("TLC3", 5000)]:
    payments[code] = amount
print(payments)
```

<details>
<summary>What it prints</summary>

```output
{'TLC3': 5000}
```

The second one replaces the first, and nobody is told. That breaks rule 3, and it costs somebody 4,500 shillings. Ask `if code in payments` before you write.

</details>

## Steps

Work from the inside out, and run the tests after every step. The number of failures should go down.

1. `reader.py`, `read_message(text)`: yours from Day 41 does nearly all of it. Instead of returning `None`, raise `BadMessage("not a payment message")`. For a date that doesn't exist, raise `BadMessage("impossible date")`.
2. `reader.py`, `read_messages(lines)`: go through all lines and return the payments, the rejected lines and the number of repeats. A dictionary with the code as key helps. Two dictionaries are `==` when all their values are equal.
3. `report.py`: `total_by_member`, `write_payments`, `write_rejected` and `summary`.
4. `statement.py`: put it together. Try it:

   ```bash
   python course.py run 42 statement.py messages.txt
   ```

   ```text
   Atieno Odhiambo: KES 500
   Baraka Mwangi: KES 600
   Halima Yusuf: KES 500
   Kevin Mutua: KES 1,500
   Njeri Kamau: KES 500
   Total: KES 3,600 in 6 payments
   Set aside: 4
   Repeated: 1
   ```

5. Open `rejected.txt`. Is there a good reason for each line? Then open `payments.csv` in a spreadsheet.
6. Check your work:

   ```bash
   python course.py test 42
   ```

If you made a Git repository on Day 39, this is a good project to put in one of your own. Commit after every step. `payments.csv` and `rejected.txt` belong in `.gitignore`: they can be made again, and they hold names and phone numbers.

## The kata: The Biggest Day

In `kata.py`, `busiest_day(payments)` returns the date on which the most money came in. If two days are equal, the earlier one wins. Without payments, it returns `None`.

## When you're stuck

- **`ModuleNotFoundError: No module named 'reader'`**: is the file next to `statement.py`, and called exactly `reader.py`?
- **`TypeError: cannot unpack non-iterable NoneType object`**: `read_messages` has no `return` yet, or it's inside the loop with only one thing.
- **Everything is rejected**: print the text and the pattern for one line that should work, or stop there with `breakpoint()` (Day 41).
- **The line numbers are wrong**: count the empty lines too. `enumerate(lines, start=1)` does, if you skip *after* counting.
- **The test finds an old `rejected.txt`**: write the file even when the list is empty.
- **The amounts sort strangely in the spreadsheet**: write the number `1500` in the CSV file, not `KES 1,500`.

## Check yourself

1. Why does `report.py` not import `re`?
2. Kevin pays 500 twice on the same day, on purpose. Does your program count both?
3. Why does the program set a line aside, when it could stop with an error?

<details>
<summary>Answers</summary>

1. It works with payments, and it doesn't care where they came from. That makes both parts easier to test and to change.
2. Yes. Each payment has its own code. Comparing names and amounts would have lost one of them.
3. One bad line shouldn't stop eleven good ones. But it mustn't be hidden either. So it goes to a person, with a reason.

</details>

You've finished Phase 3. Your programs now read files, survive bad ones, and can be used without being opened. In Phase 4 you'll learn to prove that they work, with tests of your own.

## Sources

- [Python tutorial: exception chaining](https://docs.python.org/3/tutorial/errors.html#exception-chaining)
- [Python documentation: `csv`](https://docs.python.org/3/library/csv.html)
- [Python documentation: `argparse`](https://docs.python.org/3/library/argparse.html)
