# Day 66: Project: The Yearly Report

## The brief

In January, Umoja looks back. Every year Mama Atieno spends three evenings with her paper book, a ruler and a calculator to write the yearly report. Last year she found a mistake of 200 shillings on the third evening, and began again.

This year, one command makes it: a table for the members, a chart for the wall, and an Excel file for the man who checks the books. "And what if it's wrong?" asks Mzee Ouma. A good question. So your program checks itself before it writes a single file.

## What you'll use

Everything in Phase 5, in one line of work:

```text
umoja.db  --SQL-->  payments of one year  --pandas-->  two tables  --check-->  summary.csv
                                                                               chart.png
                                                                               report.xlsx
```

`make_book.py` is ready. It builds `umoja.db` from the CSV files the first time, with all of 2026 and the first meeting of 2027.

Three things are new. **From SQL straight into pandas**, with the same placeholders as on Day 56:

```python
from contextlib import closing

import pandas as pd

from make_book import make_book

with closing(make_book()) as db:
    question = "SELECT member_id, substr(paid_on, 1, 7) AS month, amount FROM payments WHERE kind = ? LIMIT 2"
    print(pd.read_sql_query(question, db, params=("fine",)))
```

```output
   member_id    month  amount
0          4  2026-01      50
1          4  2026-02      50
```

`substr(paid_on, 1, 7)` takes the first 7 letters of the date. `AS month` gives the new column a name.

**`reindex` says which rows and columns there must be**, and in which order. What's missing is added, and what isn't on your list is dropped:

```python
import pandas as pd

table = pd.DataFrame({"fine": [50, 100], "gift": [900, 0]}, index=["2026-01", "2026-03"])
print(table.reindex(index=["2026-01", "2026-02", "2026-03"], columns=["welfare", "fine"], fill_value=0))
```

```output
         welfare  fine
2026-01        0    50
2026-02        0     0
2026-03        0   100
```

February is there now, with zeros. A pivot table alone would leave it out, and nobody would notice. But look what happened to the gift of 900: it's gone, without a word. That's why the report needs a **check**.

**A check that can fail.** Add up the money in two ways that don't depend on each other: once straight from the payments, and once from the finished table. If the two sums differ, stop. No report is better than a wrong one.

## Predict first

```python
import pandas as pd

table = pd.DataFrame({"fine": [50, 0], "welfare": [100, 100]}, index=["Kevin", "Halima"])
table["total"] = table.sum(axis="columns")
print(table["total"].tolist())
print(table.sum().tolist())
```

<details>
<summary>What it prints</summary>

```output
[150, 100]
[50, 200, 250]
```

`sum(axis="columns")` goes along each row: one sum for each person. Plain `sum()` goes down each column: fines, welfare, total. The 250 is there twice, once down and once across. If those two ever differ, something's wrong.

</details>

## Steps

Work from top to bottom, and run the tests after each function. The docstrings have the details.

**`tables.py`**, from the database to the tables:

1. `read_members(db)`: `id` and `name`, by id.
2. `read_year(db, year)`: `member_id`, `month`, `kind` and `amount` for one year, from 1 January to 31 December, in the order of the payments' ids.
3. `member_table(payments, members)`: one row for every member, one column for each of `KINDS`, and a `total`. Pivot by `member_id`, then `reindex`. Put the names in last: `table.insert(0, "name", ...)` adds a column at the front, and `reset_index(drop=True)` throws the old labels away.
4. `month_table(payments, year)`: the same for the 12 months.

**`report.py`**, from the tables to the files:

5. `check_totals(payments, tables)`: compare each table's `total` with the payments. Raise a `ValueError` that names both sums.
6. `draw_months(months, year)`: a bar chart of the contributions, by all the rules of Day 64.
7. `save_workbook(members, months, path)`: two sheets with `ExcelWriter`. Inside the `with`, `writer.sheets["Members"]` is the openpyxl sheet, so you can format it as you did yesterday.
8. `make_report(db, year, folder)`: put it together. Read, build, check, and only then write.

```bash
python course.py test 66
python course.py run 66 report.py 2026
```

Open the folder `report-2026` in your `starter` folder, and look at all three files as Mama Atieno would. The year's total should be `KES 95,350`.

**Try the check.** Open `tables.py`, take `"repayment"` out of `KINDS`, and run the report again. It should refuse, and name both sums. Then put it back.

**Before you send it:** the report says who paid which fines. It's for the members. For the wall, use the chart, which has no names in it.

## The kata: Up or Down?

In `kata.py`, `change(before, now)` compares two years: `change(50000, 56000)` is `"+12%"`, and `change(1000, 970)` is `"-3%"`. In an f-string, `:+d` always shows the sign of a whole number. If it rounds to 0, say `"no change"`. If there was nothing before, you can't divide: say `"new"`, or `"no change"` if there's still nothing.

## When you're stuck

- **Members without payments are missing**: `reindex(index=members["id"], ...)` brings them back, with zeros.
- **Two people with the same name are added together**: you grouped by name. Group by `member_id`, and put in the names at the end.
- **All the names are `NaN`**: `members["name"]` has the labels 0, 1, 2, and your table has the ids 1, 2, 3. pandas puts values where the **labels** fit. Use `members["name"].tolist()`, which has no labels.
- **`KeyError: 'total'`** in `check_totals`: make the column `total` in both tables.
- **The report for 2026 has January 2027 in it**: check the `BETWEEN`, and that you pass both dates.
- **I changed `payments.csv`, but the report stays the same**: `umoja.db` was built from the old file. Delete it, and it's built again.

## Check yourself

1. Why check the totals **before** writing the files?
2. Both ways of adding up give the same sum. Is the report surely right?
3. Musa's total is lower than most. Does the report say why?

<details>
<summary>Answers</summary>

1. If you write first, a wrong report may be lying in the folder when the program stops. Somebody will find it and print it.
2. No. If Njeri typed 50 instead of 500, both sums have the same mistake in them. The check finds mistakes in your program, not in the data. For the data, compare with the paper book.
3. No, it only shows a difference: 5,000 in contributions, and a joining fee. Musa joined in March. Numbers show **what** happened. For **why**, ask people.

</details>

## What you can do now

You can keep data safe in a database, ask it questions, fetch more from other computers, and turn it into something people can read. In Phase 6, Umoja gets a website, so the members can look for themselves.

## Sources

- [pandas: `read_sql_query`](https://pandas.pydata.org/docs/reference/api/pandas.read_sql_query.html)
- [pandas: `DataFrame.reindex`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.reindex.html)
- [Python documentation: `argparse`](https://docs.python.org/3/library/argparse.html)
