# Day 65: The Spreadsheet Everyone Has

## The brief

Mama Atieno looked at your program's output in the terminal, and nodded politely. Then she asked: "Can you send it to me in Excel?" She has it on her laptop, so has the bank, and so has the man who checks the books every year.

You can write the best program in the world. If people can't open the result, it doesn't count. Today you make Excel files that are pleasant to use, and read the ones that people send you.

## What you'll use

An Excel file (`.xlsx`) is a **workbook**. It has one or more **sheets**, and a sheet has cells with names such as `B2`: column B, row 2. The package **openpyxl** reads and writes them. You don't need Excel for it, and LibreOffice, which is free, opens the files too.

```python
from openpyxl import Workbook, load_workbook

book = Workbook()
sheet = book.active
sheet.title = "Payments"
sheet.append(["Name", "Amount"])
sheet.append(["Halima Yusuf", 500])
sheet["A3"] = "Kevin Mutua"
sheet["B3"] = 50
book.save("try.xlsx")

for row in load_workbook("try.xlsx")["Payments"].iter_rows(values_only=True):
    print(row)
```

```output
('Name', 'Amount')
('Halima Yusuf', 500)
('Kevin Mutua', 50)
```

- **`book.active`** is the first sheet of a new workbook.
- **`append`** adds a row at the end. `sheet["B3"] = ...` writes into one cell. Rows and columns count from **1**, not from 0.
- **`iter_rows(min_row=2, max_col=2, values_only=True)`** gives a tuple for each row, here from row 2 on, and only the first two columns. Without `values_only`, you get the cells themselves, so that you can change how they look.

**How it looks is separate from what it is.** The amount stays the number 1500. A **number format** makes Excel show it as `1,500`:

```text
cell.number_format = "#,##0"          a comma for the thousands, no decimals
cell.font = Font(bold=True)           from openpyxl.styles import Font
sheet.column_dimensions["A"].width = 24
sheet.freeze_panes = "A2"             everything above A2 stays in view when you scroll
```

Never write the text `"KES 1,500"` into a cell. It looks nice, but nobody can add it up any more.

**Formulas.** Text that starts with `=` becomes a formula. If somebody corrects an amount later, the total follows. But openpyxl only writes the formula down. It doesn't work it out:

```python
from openpyxl import Workbook

sheet = Workbook().active
sheet.append([500])
sheet.append([50])
sheet.append(["=SUM(A1:A2)"])
print(sheet["A3"].value)
```

```output
=SUM(A1:A2)
```

Excel does the sum when it opens the file. If your program needs the total, add it up in Python.

**With pandas,** a whole table goes into a sheet with one line: `table.to_excel("file.xlsx", index=False)`. For several sheets in one file, open an `ExcelWriter`:

```python
import pandas as pd

fines = pd.DataFrame({"name": ["Kevin Mutua"], "amount": [50]})
with pd.ExcelWriter("two.xlsx") as writer:
    fines.to_excel(writer, sheet_name="Fines", index=False)
    fines.to_excel(writer, sheet_name="Copy", index=False)
print(pd.read_excel("two.xlsx", sheet_name="Fines").to_dict("records"))
```

```output
[{'name': 'Kevin Mutua', 'amount': 50}]
```

Use pandas for whole tables, and openpyxl when you care about how it looks. pandas uses openpyxl for the work, so the two get on well.

## Predict first

```python
from openpyxl import Workbook

sheet = Workbook().active
sheet["C5"] = "Karibu"
print(sheet.max_row, sheet.max_column)
sheet.append(["Asante"])
print(sheet["A6"].value, sheet["A1"].value)
```

<details>
<summary>What it prints</summary>

```output
5 3
Asante None
```

The sheet reaches down to row 5 and across to column C, the third one. `append` goes below the last row that was used, so into row 6. An empty cell is `None`. Files made by people are full of those.

</details>

## Steps

All in `sheets.py`:

1. `write_list(rows, path)`: headings, one row for each member, and a row `Total` with a formula. Three rows of data are in B2 to B4, so the formula is `=SUM(B2:B4)`. Make the headings bold, format the amounts and the total, and set the width and the frozen row.
2. `read_list(path)`: read such a file, also when a person made it. Skip the headings, rows without a name, and the row `Total`. If an amount isn't an `int`, raise a `ValueError` with the row's number, so that the person can find it.
3. `save_tables(tables, path)`: a dictionary of pandas tables becomes one file with a sheet for each.
4. Run it, and open `members.xlsx` and `book.xlsx` from your `starter` folder in Excel or LibreOffice. Change an amount, and watch the total.

   ```bash
   python course.py run 65 sheets.py
   python course.py test 65
   ```

## The kata: What's Column 28 Called?

Excel names its columns A to Z, then AA, AB and so on. In `kata.py`, `column_name(number)` turns 1 into `A`, 26 into `Z`, 27 into `AA` and 703 into `AAA`. It's like counting with 26 digits, but without a zero. That's why you take away 1 **before** each division: `divmod(number - 1, 26)` gives the rest of the number and the last letter. (openpyxl has a function for this. Write your own.)

## When you're stuck

- **`PermissionError` when saving**: the file is open in Excel. On Windows, Excel locks it. Close it there and run again.
- **`ValueError: Row or column values must be at least 1`**: you counted from 0.
- **`TypeError: Value must be a list, tuple, range or generator, or a dict`**: `append` wants a whole row: `sheet.append(["Total"])`, not `sheet.append("Total")`.
- **The total is `None` when I read it**: you opened the file with `data_only=True`. That gives the results Excel worked out the last time it saved the file, and Excel has never seen this one.
- **The phone numbers lost their `0`**: they were numbers before you wrote them. Read the CSV with `dtype={"phone": "str"}` (Day 62).
- **Somebody's name starts with `=`**: openpyxl would make it a formula. For names typed by strangers, set `cell.data_type = "s"` after writing, so that it stays text.

## Check yourself

1. Why write a formula for the total, and not the number?
2. Why shouldn't Excel be the place where Umoja keeps its book?
3. Your program reads a sheet by a fixed place: "the amount is in column B". What could go wrong?

<details>
<summary>Answers</summary>

1. Because people change things in a spreadsheet. A formula follows, and a number would be wrong without anybody noticing.
2. Nothing in it stops a wrong entry, two people can't safely write at once, and there are soon five copies. Keep the data in the database (Day 55), and make an Excel file whenever somebody wants one.
3. Somebody adds a column in front of it. It's safer to look for the heading `Amount` in row 1, or to check that it's where you expect.

</details>

## Sources

- [openpyxl: tutorial](https://openpyxl.readthedocs.io/en/stable/tutorial.html)
- [openpyxl: working with styles](https://openpyxl.readthedocs.io/en/stable/styles.html)
- [pandas: `ExcelWriter`](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
