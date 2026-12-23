# Day 31: Rows and Columns

## The brief

Mama Atieno's nephew types the payments into a spreadsheet. She'd like the totals for each member, and she'd like to open them in her spreadsheet again. Your program needs a kind of file that both can read.

There is one, and nearly every program in the world can read and write it.

## What you'll use

A **CSV** file is a table saved as plain text. CSV stands for "comma-separated values". Each line is a row, and commas separate the columns. This is `payments.csv`:

```text
date,member,amount,note
2026-12-12,Halima,500,
2026-12-12,Kevin,500,"late, paid by M-Pesa"
2026-12-12,Njeri,600,"savings, and 100 for welfare"
2027-01-09,Halima,700,
2027-01-09,Kevin,500,"late, again"
```

Why not cut each line with `split(",")`? Look at Kevin's note. It has a comma *inside*, so it's in quotes:

```python
line = '2026-12-12,Kevin,500,"late, paid by M-Pesa"'
print(len(line.split(",")), "pieces, but there are 4 columns")
```

```output
5 pieces, but there are 4 columns
```

The **`csv`** module knows about the quotes. `csv.DictReader` reads the first line as headings and gives each other row as a dictionary, like the table of Day 23:

```python
import csv

with open("payments.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        if row["member"] == "Kevin":
            print(row["date"], repr(row["amount"]), row["note"])
```

```output
2026-12-12 '500' late, paid by M-Pesa
2027-01-09 '500' late, again
```

- `repr` shows a value the way you'd type it. The quotes around `'500'` tell you it's **text**. Everything in a CSV file is text, so turn amounts into numbers with `int()`.
- **`newline=""`** tells `open` to leave the line ends alone, because the `csv` module looks after them itself. Without it, files written on Windows get an empty line after every row. Write it every time, for reading and writing.

### Writing

`csv.writer` writes one list as one row, and adds quotes where they're needed:

```python
import csv

with open("test.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["member", "note"])
    writer.writerow(["Halima", "tailor, dressmaker"])

with open("test.csv", encoding="utf-8") as file:
    print(file.read())
```

```output
member,note
Halima,"tailor, dressmaker"
```

`writer.writerows(rows)` writes a whole list of rows at once.

## Predict first

```python
import csv

with open("payments.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

print(len(rows))
print(rows[0]["amount"] + rows[1]["amount"])
```

<details>
<summary>What it prints</summary>

```output
5
500500
```

There are six lines in the file, but the first one holds the headings. And `"500" + "500"` joins two texts. No error, only a wrong answer, which is worse. Turn amounts into numbers as soon as you've read them.

</details>

## Steps

1. `payments.py`, `read_payments(filename)`: return a list of dictionaries, one for each row, with the amount as an `int`.
2. `total_by_member(payments)`: take that list, and return a dictionary with each member's total (counting with `get`, Day 22).
3. `write_totals(filename, totals)`: write a CSV file with the headings `member,total` and a row for each member, sorted by name.
4. Check your work:

   ```bash
   python course.py test 31
   ```

5. Join them: write three lines under your functions that read `payments.csv` and write `totals.csv`, and run `python course.py run 31 payments.py`. Open `totals.csv` in a spreadsheet program. Halima should have 1200, Kevin 1000 and Njeri 600.

## The kata: The Other Comma

Where people write `2,50` for two and a half, a comma can't also separate columns. There, spreadsheets often save CSV files with `;` instead. The reader takes a `delimiter`, which is the character between the columns: `csv.reader(file, delimiter=";")`. It gives each row as a list, headings included.

In `kata.py`, `to_commas(source, target)` reads such a file and writes the same rows with commas to `target`.

## When you're stuck

- **`KeyError: 'amount'`**: the heading isn't exactly `amount`. Print `rows[0]` to see what the names really are. If the first name starts with `\ufeff`, the file comes from Excel, which puts a hidden mark at the start. Read it with `encoding="utf-8-sig"`.
- **`ValueError: invalid literal for int() with base 10: ''`**: an amount is empty in the file.
- **There's an empty line after every row**: `newline=""` is missing in the `open` for writing.
- **Each letter is in its own column**: `writerow("Halima")` got a text, and it takes a text apart letter by letter. Give it a list: `writerow(["Halima"])`.
- **The spreadsheet shows one column**: it expects `;`. Import the file from the menu and choose the comma.

## Check yourself

1. Why is `line.split(",")` not good enough?
2. What type is `row["amount"]` right after reading?
3. Can a CSV file remember that a column is bold, or that a cell is a sum?

<details>
<summary>Answers</summary>

1. A value may have a comma in it. Then it's in quotes, and `split` cuts it in two.
2. Text. CSV has no numbers or dates, only text.
3. No. It holds only the values. That's why every program can read it. Real Excel files come on Day 65.

</details>

## Sources

- [Python documentation: `csv`](https://docs.python.org/3/library/csv.html)
- [RFC 4180: the usual format for CSV files](https://www.rfc-editor.org/rfc/rfc4180)
