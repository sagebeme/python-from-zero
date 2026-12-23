# Day 63: Group and Clean

## The brief

Njeri typed in the last quarter from paper, late in the evening. Some kinds have a capital letter, some have a space too many. Two payments are in there twice. In three rows the amount is empty, because she couldn't read it.

"How much did each of us pay?" asks Mama Atieno. The computer would answer at once, and the answer would be wrong. Real data is almost never clean. Today you clean it first, in the open, and then you answer.

## What you'll use

**Look before you clean.** `value_counts()` shows what's in a column, and how often. Mistakes in typing stand out:

```python
import pandas as pd

payments = pd.read_csv("payments.csv")
print(payments["kind"].str.upper().value_counts().to_dict())
print(payments.isna().sum().to_dict())
```

```output
{'CONTRIBUTION': 36, 'WELFARE': 33, 'FINE': 8, 'WELFARE ': 2, ' WELFARE': 1}
{'paid_on': 0, 'phone': 0, 'kind': 0, 'amount': 3, 'code': 20}
```

For the computer, `'WELFARE'` and `'WELFARE '` are two different kinds. `.str.strip()` and `.str.lower()` (Day 25, now for a whole column) make them one.

**Missing values.** `isna()` is `True` where nothing is. `NaN` has a side effect: a column of whole numbers with a hole in it becomes `float`, because `NaN` is a float.

```python
import pandas as pd

amounts = pd.Series([500, None, 100])
print(amounts.tolist())
print(amounts.sum(), amounts.isna().sum())
```

```output
[500.0, nan, 100.0]
600.0 1
```

`sum` skips the hole and says nothing. Is 600 right? You don't know. A missing amount is **not 0**, so never fill it in with 0 to make it go away. Here you put such rows aside, for somebody who has the paper book. When no holes are left, `astype({"amount": "int64"})` makes whole shillings again.

**Repeated rows.** `duplicated()` marks everything that was there before. But look at what it does with holes:

```python
import pandas as pd

codes = pd.Series(["TLC4K7QX2M", "TLC4K7QX2M", None, None])
print(codes.duplicated().tolist())
```

```output
[False, True, False, True]
```

Two empty codes count as "the same". They're two different cash payments. If you drop everything marked here, real money disappears.

**Groups.** `groupby` is SQL's `GROUP BY` (Day 56):

```python
import pandas as pd

payments = pd.DataFrame({"phone": ["105", "104", "105"], "amount": [500, 50, 100]})
print(payments.groupby("phone", as_index=False)["amount"].sum())
```

```output
  phone  amount
0   104      50
1   105     600
```

**Merging** is SQL's `JOIN` (Day 57). `how="left"` keeps every row of the left table, also when nothing fits:

```python
import pandas as pd

members = pd.DataFrame({"name": ["Halima", "Musa"], "phone": ["105", "112"]})
totals = pd.DataFrame({"phone": ["105"], "amount": [600]})
print(members.merge(totals, on="phone", how="left"))
```

```output
     name phone  amount
0  Halima   105   600.0
1    Musa   112     NaN
```

This `NaN` is another matter: we know that Musa has no payments, so here 0 is the truth. `fillna({"amount": 0})` fills it in.

**A pivot table** turns the kinds into columns. You say what goes down the side, what goes along the top, and what to add up:

```python
import pandas as pd

rows = [("Oct", "fine", 50), ("Oct", "fine", 100), ("Oct", "welfare", 100), ("Nov", "welfare", 100)]
payments = pd.DataFrame(rows, columns=["month", "kind", "amount"])
print(payments.pivot_table(index="month", columns="kind", values="amount", aggfunc="sum", fill_value=0))
```

```output
kind   fine  welfare
month               
Nov       0      100
Oct     150      100
```

Write `aggfunc="sum"` every time. Without it, you get the **average**.

## Predict first

```python
import pandas as pd

paid = pd.DataFrame({"name": ["Halima", "Kevin", "Halima"], "amount": [500, None, 300]})
print(paid.groupby("name")["amount"].sum().to_dict())
print(paid.groupby("name")["amount"].count().to_dict())
print(paid.groupby("name")["amount"].mean().to_dict())
```

<details>
<summary>What it prints</summary>

```output
{'Halima': 800.0, 'Kevin': 0.0}
{'Halima': 2, 'Kevin': 0}
{'Halima': 400.0, 'Kevin': nan}
```

It says that Kevin paid 0. The truth is that nobody could read what he paid. The sum of nothing is 0, and that looks like a fact. That's why you set missing amounts aside **before** you group.

</details>

## Steps

All in `tidy.py`. Look at `payments.csv` first, and find the trouble with your own eyes.

1. `clean(payments)`: return two tables, `good, unclear`.
   - Make the kinds tidy.
   - Drop a row if its M-Pesa code was there before. Rows without a code all stay.
   - Rows without an amount go to `unclear`. The others go to `good`, with whole numbers.
2. `member_totals(payments, members)`: `name` and `total` for **every** member, in the order of the members' table.
3. `month_table(payments)`: months down the side, kinds along the top.
4. Check your work:

   ```bash
   python course.py test 63
   python course.py run 63 tidy.py
   ```

   It should say `80 rows: 75 good, 3 without an amount`. The other two were there twice. **Always account for every row**: 75 + 3 + 2 = 80.

Your program never changes `payments.csv`. Keep the raw file as it came. Then you can always check what you did, and do it differently.

## The kata: Slices of the Whole

In `kata.py`, `shares(payments)` returns how many percent of the money each kind is, with one decimal, the biggest first: `{"contribution": 90.9, "fine": 9.1}`. You can divide a whole `Series` by one number, and `to_dict()` makes the dictionary.

## When you're stuck

- **Only 59 rows are left after cleaning**: `drop_duplicates("code")` threw away the cash. Ask for both: the code isn't missing, **and** it was there before.
- **`ValueError` or `IntCastingNaNError` in `astype`**: there's still a hole in the column. Take those rows out first.
- **`KeyError: 'month'`**: you have to make the column before you can group by it (`with_month`, yesterday).
- **After a `merge` there are more rows than before**: a phone number is in the right-hand table twice. Compare `len` before and after every merge.
- **After a `merge` everything is `NaN`**: the phone numbers are text in one table and numbers in the other, or one has lost its `0`. Usually pandas refuses with a `ValueError` that says so. Print `dtypes` of both.

## Check yourself

1. Why not fill the three missing amounts with the usual amounts, 100, 50 and 100?
2. Why does `clean` return the unclear rows instead of dropping them?
3. A member is missing from your list of totals. Which word did you forget?

<details>
<summary>Answers</summary>

1. That would be a guess that looks like a fact. A person with the paper book can find out. If you ever do fill in a guess, say so next to the result.
2. Because it's somebody's money. The total is only right together with the sentence "three payments aren't in it".
3. `how="left"`. Without it, `merge` keeps only those found in both tables, like a plain `JOIN`.

</details>

## Sources

- [pandas: working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)
- [pandas: group by](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [pandas: merge, join and concatenate](https://pandas.pydata.org/docs/user_guide/merging.html)
- [pandas: `pivot_table`](https://pandas.pydata.org/docs/reference/api/pandas.pivot_table.html)
