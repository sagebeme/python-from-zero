# Day 23: A Table of Members

## The brief

You now have a dictionary with phone numbers and another one with savings. A member who leaves must be taken out of both, and a new one written into both. One day somebody will forget one of them.

Her paper book has one line for each member, with everything on it. Today you build that page. Most of the data you'll ever meet, from spreadsheets to websites, has this shape.

## What you'll use

### One member is a dictionary

The keys say what each value means:

```python
halima = {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500}
print(halima["name"])
halima["savings"] = halima["savings"] + 500
print(halima["savings"])
```

```output
Halima Yusuf
5000
```

From today, **a member always has these three keys**: `name`, `phone` and `savings`. The savings are whole shillings.

### The whole group is a list of them

```python
members = [
    {"name": "Njeri Kamau", "phone": "0700000103", "savings": 6000},
    {"name": "Kevin Mutua", "phone": "0700000104", "savings": 1500},
    {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500},
]
print(members[1]["name"])
for member in members:
    print(f"{member['name']} has KES {member['savings']:,}")
```

```output
Kevin Mutua
Njeri Kamau has KES 6,000
Kevin Mutua has KES 1,500
Halima Yusuf has KES 4,500
```

Read `members[1]["name"]` from the left: from the list, take number 1. That's a dictionary. From it, take the name.

It's a table. Each dictionary is a row, each key is a column:

| name | phone | savings |
|---|---|---|
| Njeri Kamau | 0700000103 | 6000 |
| Kevin Mutua | 0700000104 | 1500 |
| Halima Yusuf | 0700000105 | 4500 |

(Inside the f-string, `'name'` has single quotes because the f-string itself uses double ones. That keeps them apart for the reader.)

### Finding one

Go through the rows, and return as soon as you've found it. `return` leaves the loop and the function at once (Day 15):

```python
def find_by_name(members, name):
    for member in members:
        if member["name"] == name:
            return member
    return None


members = [
    {"name": "Kevin Mutua", "phone": "0700000104", "savings": 1500},
    {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500},
]
found = find_by_name(members, "Halima Yusuf")
found["savings"] = 5000
print(members[1]["savings"])
print(find_by_name(members, "Musa Hassan"))
```

```output
5000
None
```

Look at two things here:

- `return None` stands **after** the loop. Only when all rows have been looked at do you know that nobody fits.
- `found` is the row itself, not a copy (Day 19). Changing it changes the book. Here that's what we want.

### Grouping

"Who paid in which month?" Now it's the other way round: a dictionary with a list under each key.

```python
payments = [
    {"name": "Halima", "month": "October"},
    {"name": "Kevin", "month": "November"},
    {"name": "Njeri", "month": "October"},
]
by_month = {}
for payment in payments:
    month = payment["month"]
    if month not in by_month:
        by_month[month] = []
    by_month[month].append(payment["name"])
print(by_month)
```

```output
{'October': ['Halima', 'Njeri'], 'November': ['Kevin']}
```

It's the counting loop from yesterday with one difference. A new key starts with an empty list instead of 0, and then you append.

## Predict first

```python
members = [{"name": "Kevin", "savings": 1500}, {"name": "Musa", "savings": 700}]
last = members[-1]
last["savings"] = 900
print(members[1]["savings"])
print(len(members[0]))
```

<details>
<summary>What it prints</summary>

```output
900
2
```

`last` is a second name for Musa's row, so the change shows in `members` too. `members[0]` is one dictionary with two entries, so its length is 2.

</details>

## Steps

All in `table.py`:

1. `find(members, phone)`: return the member with this phone number, or `None`.
2. `total_savings(members)`: return what all members have saved together.
3. `below(members, amount)`: return a list with the **names** of the members who have saved less than `amount`.
4. `group_by_month(payments)`: each payment is a dictionary with `name`, `month` and `amount`. Return a dictionary: for each month, a list of the names. This is the example above, but write it without looking.
5. Check your work:

   ```bash
   python course.py test 23
   ```

## The kata: Turn the Table

Some programs want the table by columns instead of rows. In `kata.py`, `columns(members)` returns a dictionary of three lists. For the members Kevin and Halima from above:

```text
{"name": ["Kevin Mutua", "Halima Yusuf"], "phone": ["0700000104", "0700000105"], "savings": [1500, 4500]}
```

With no members, the three lists are there, but empty.

## When you're stuck

- **`TypeError: list indices must be integers or slices, not str`**: you wrote `members["name"]`. `members` is the list. Take one row first, for example in a `for` loop.
- **`KeyError: 'saving'`**: the key is spelled `savings`.
- **`find` works only for the first member**: `return None` stands inside the loop, so the function gives up after the first row. Move it left, in line with `for`.
- **`KeyError: 'October'` while grouping**: there's no list for October yet. Make an empty one first.
- **Each month has only one name**: you make a new empty list every time. Do it only when the month isn't in the dictionary.

## Check yourself

1. Why is a list of dictionaries better than three separate lists for names, phones and savings?
2. `find` returned a member, and you changed their savings. Do you have to put them back in the list?
3. Why does `find` look for the phone number and not for the name?

<details>
<summary>Answers</summary>

1. What belongs together stays together. Remove one row, and nothing else gets out of step.
2. No. It's the same dictionary that's in the list.
3. Two members can have the same name. No two have the same number.

</details>

## Sources

- [Python tutorial: data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python documentation: `dict`](https://docs.python.org/3/library/stdtypes.html#dict)
