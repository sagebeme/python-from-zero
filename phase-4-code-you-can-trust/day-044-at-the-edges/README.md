# Day 44: At the Edges

## The brief

Halima has saved 4,000 shillings. She asks for a loan of exactly 12,000, for a second sewing machine. The rule says "up to three times their own savings". The program says no.

"I tested it," you say. You had: with 5,000, which is fine, and with 50,000, which isn't. Between those two there's one number where the answer changes, and that's where the mistake was. Mzee Ouma always asks "and what if?". Today you learn to ask it like he does.

## What you'll use

**Edges.** Most mistakes sit where the answer changes, or where there's nothing. An **edge case** is an input from such a place. For each function, ask:

- What's the last value that's still allowed, and the first one that isn't?
- What about 0, a negative number, an empty list, an empty text, a file that isn't there?
- What if it happens twice?

**Many examples, one test.** Five tests that differ in one number are tiring to write. `parametrize` runs one test with every line of a list:

```python
import pytest


@pytest.mark.parametrize(
    "minutes, fine",
    [
        (0, 0),
        (1, 50),
        (90, 50),
    ],
)
def test_fine_for_minutes_late(minutes, fine):
    assert fine_for_minutes(minutes) == fine
```

The text at the top names the parameters. Each packet (a tuple, Day 21) fills them once. That's three tests, and each one is counted alone. The line with **`@`** sticks something extra onto the function under it. It's called a **decorator**. On Day 53 you'll make your own. Until then, copy the shape.

**Is it refused?** On Day 34 you wrote functions that `raise` an error. `pytest.raises` tests that. The test passes only if the error comes:

```python
import pytest
from borrow import may_borrow

with pytest.raises(ValueError):
    may_borrow(-500, 4000)
print("It was refused, as it should be.")
```

```output
It was refused, as it should be.
```

**Things a test needs.** A **fixture** is a function that prepares something. A test asks for it by writing its name between the brackets:

```python
import pytest


@pytest.fixture
def book():
    return {"Halima Yusuf": 4000}


def test_two_shillings_more(book):
    book["Halima Yusuf"] += 2
    assert book["Halima Yusuf"] == 4002
```

pytest sees the word `book`, runs the fixture, and hands over what it returns. **Every test gets a new one**, so one test can't spoil it for the next.

pytest brings some fixtures along. The most useful is **`tmp_path`**: a new, empty folder for this test only, as a `Path` (Day 30). Use it for every test that writes a file. Then your real book is never touched.

## Predict first

How many tests does this make?

```python
import pytest


@pytest.mark.parametrize("name", ["Halima", "", "  "])
def test_length(name):
    assert len(name) > 0
```

<details>
<summary>How many, and which fail</summary>

Three tests, and one fails: the empty text `""` has length 0. The two spaces pass, because a space is a character too. Is a name of two spaces a name? That's what edges are good for: they ask questions the rules forgot.

</details>

## Steps

1. Read `borrow.py`. It's right this time. Write down on paper: for savings of 4,000, which amount is the last one allowed, and which is the first one refused?
2. In `test_borrow.py`, write one test with `parametrize` for those edges, and one with `pytest.raises` for amounts that aren't a loan at all. Zero is an edge too.

   ```bash
   python course.py run 44 test_borrow.py
   ```

3. Read `book.py`. In `test_book.py` there's a fixture ready, `book`. Write these tests, each with `tmp_path`:
   - what you save is what you load, with the amounts as numbers
   - saving a second time replaces the old file
   - loading a file that doesn't exist gives an empty book

   ```bash
   python course.py run 44 test_book.py
   ```

4. Let us put mistakes into both files, and see if your tests notice:

   ```bash
   python course.py test 44
   ```

## The kata: The Six Numbers

For a rule like "from 1 to 10 guests", there are six numbers worth testing: each edge, and its neighbours. In `kata.py`, write `edges(low, high)`, which lists them from small to large. When the edges are close together, some neighbours are the same number. Each comes only once (sets, Day 24).

`edges(1, 10)` returns `[0, 1, 2, 9, 10, 11]`.

## When you're stuck

- **`Failed: DID NOT RAISE`** and then the name of the error: the code inside `with pytest.raises(...)` ran without an error. Is that line the one that should be refused?
- **My `pytest.raises` test passes, but the next line in it never runs**: when the error comes, Python leaves the `with` block at once. Put only the one call inside it.
- **`function uses no argument 'fine'`**: the names in the text of `parametrize` and the names between the test's brackets must be the same.
- **`fixture 'bok' not found`**: a spelling mistake, or the `@pytest.fixture` line is missing.
- **`TypeError: 'NoneType' object is not subscriptable`** in a test with a fixture: the fixture has no `return`.

## Check yourself

1. The rule says "at least 8 members". Which two numbers do you test first?
2. Why not write to `book.csv` in the course's folder in a test?
3. One test changes the `book` from the fixture. Does the next test see the change?

<details>
<summary>Answers</summary>

1. 7 and 8: the last that isn't enough, and the first that is.
2. The test could overwrite a real file, and an old file from yesterday's test could change today's result. `tmp_path` is new and empty each time.
3. No. The fixture runs again for each test.

</details>

## Sources

- [pytest: how to parametrize tests](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [pytest: how to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [pytest: temporary folders](https://docs.pytest.org/en/stable/how-to/tmp_path.html)
