# Day 62: A Smarter Table

## The brief

The year is over, and Mama Atieno has 300 payments and many questions. For the last quarter, SQL was fine. But now one question leads to the next: "And without the fines? And only since June? And what if I correct that one?"

For playing with a table like this, Python has **pandas**. It holds a whole table in one variable, and works on a column at a time, without loops. It's what most people who work with data in Python use every day.

## What you'll use

You installed pandas on Day 38. Everybody shortens its name to `pd`. A table is a **`DataFrame`**, and one column of it is a **`Series`**:

```python
import pandas as pd

payments = pd.DataFrame({"name": ["Halima", "Kevin", "Kevin"], "amount": [500, 50, 500]})
print(payments)
print(payments["amount"].sum())
```

```output
     name  amount
0  Halima     500
1   Kevin      50
2   Kevin     500
1050
```

The numbers on the left are the **index**, the label of each row. A row keeps its label, also when you sort or leave out others.

**Reading a CSV file** takes one line. Look closely at what comes out:

```python
import pandas as pd

payments = pd.read_csv("payments.csv")
print(payments.head(3))
```

```output
      paid_on      phone          kind  amount code
0  2026-01-10  700000101  contribution     500  NaN
1  2026-01-10  700000101       welfare     100  NaN
2  2026-01-10  700000102  contribution     500  NaN
```

`head(3)` shows the first three rows. Two things went wrong without a word:

- The phone numbers lost their first `0`. pandas saw digits and made numbers. Tell it that they're text: `dtype={"phone": "str"}`.
- `paid_on` is still text. Ask for dates: `parse_dates=["paid_on"]`.

`NaN` means "nothing here". These were paid in cash, so there's no M-Pesa code. After reading a file, always look at `head()` and at `payments.dtypes`, which names the type of each column.

**Choosing rows.** Compare a column with something, and you get a `True` or `False` for each row. Put that between `[ ]`, and only the `True` rows stay:

```python
import pandas as pd

payments = pd.DataFrame({"name": ["Halima", "Kevin", "Kevin"], "amount": [500, 50, 500]})
print((payments["amount"] > 100).tolist())
print(payments[(payments["amount"] > 100) & (payments["name"] == "Kevin")])
```

```output
[True, False, True]
    name  amount
2  Kevin     500
```

Between two such questions, write `&` for "and" and `|` for "or", with **brackets** around each one. `and` and `or` don't work on whole columns.

**Choosing cells.** `table.loc[rows, "column"]` means exactly these cells. It's also the way to change them:

```python
import pandas as pd

payments = pd.DataFrame({"name": ["Halima", "Kevin", "Kevin"], "amount": [500, 50, 500]})
new = payments.copy()
new.loc[new["name"] == "Kevin", "amount"] = 0
print(new["amount"].tolist())
print(payments["amount"].tolist())
```

```output
[500, 0, 0]
[500, 50, 500]
```

`copy()` is there for the same reason as on Day 19: `=` never copies.

**A new column** comes from the old ones. `table.assign(double=table["amount"] * 2)` returns a **new** table with one column more. Text columns have their tools under `.str` (`.str.upper()`, `.str.len()`), and dates under `.dt` (`.dt.strftime("%Y-%m")`, as on Day 36).

## Predict first

Njeri wants to cancel the fines. What's in the table afterwards?

```python
import pandas as pd

payments = pd.DataFrame({"kind": ["fine", "welfare"], "amount": [50, 100]})
payments[payments["kind"] == "fine"]["amount"] = 0
print(payments["amount"].tolist())
```

<details>
<summary>What it prints</summary>

```output
[50, 100]
```

Nothing changed. `payments[...]` makes a new table with the fines. The `= 0` changes that one, and then it's thrown away. pandas prints a warning about it, a `ChainedAssignmentError`. With one `.loc` it works: `payments.loc[payments["kind"] == "fine", "amount"] = 0`. The rule: **never two pairs of `[ ]` on the left of `=`**.

</details>

## Steps

`payments.csv` has all of 2026. All the functions are in `table.py`:

1. `read_payments(path)`: read the file with real dates, and with phone numbers as text.
2. `choose(payments, kind, start, end)`: the rows of one kind between two days, both included. You can compare a date column with text like `"2026-10-01"`.
3. `with_month(payments)`: a new table with a column `month`, like `"2026-01"`.
4. `correct(payments, code, amount)`: Njeri typed a wrong amount. Return a new table with the right one. If no row has this code, raise a `ValueError` that names it. `(column == value).any()` says whether there's at least one `True`.
5. Check your work:

   ```bash
   python course.py test 62
   python course.py run 62 table.py
   ```

The first run may take a few seconds. pandas is big, and Python has to load it.

## The kata: The Longest Name

The name badges have to fit everybody. In `kata.py`, `longest_name(names)` gets a `Series` of names and returns the longest. No loop: `.str.len()` gives the lengths, and `.idxmax()` gives the **label** of the biggest one.

## When you're stuck

- **`ValueError: The truth value of a Series is ambiguous`**: you wrote `and` or `or` between two columns, or used a column in an `if`. Use `&` and `|`, or `.any()`.
- **A `TypeError` about `&`**: the brackets around each question are missing. Without them, Python does the `&` first.
- **`KeyError: 'Amount'`**: there's no such column. Print `payments.columns`. Capitals and spaces count.
- **`ChainedAssignmentError`**: two pairs of `[ ]` on the left of `=`. Use one `.loc[rows, "column"]`.
- **My change shows up in the old table too**: `copy()` is missing.

## Check yourself

1. You choose some rows, and the first one has the index 20. Where are rows 0 to 19?
2. `payments[payments["amount"] > 100]` and `payments["amount"] > 100`: what's the difference?
3. When would you use the database (Day 56), and when pandas?

<details>
<summary>Answers</summary>

1. Left out. A row keeps its label. For the first row by position, whatever its label, use `.iloc[0]`.
2. The second is a column of `True` and `False`. The first uses that column to choose rows, and is a table.
3. The database keeps the data safe, with rules, for many programs. pandas is for thinking about a copy of it: trying, cleaning, comparing. They're often used together, as you'll do on Day 66.

</details>

## Sources

- [pandas: 10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [pandas: indexing and selecting data](https://pandas.pydata.org/docs/user_guide/indexing.html)
- [pandas: Copy-on-Write](https://pandas.pydata.org/docs/user_guide/copy_on_write.html)
