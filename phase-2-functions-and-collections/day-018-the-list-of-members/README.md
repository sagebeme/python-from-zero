# Day 18: The List of Members

## The brief

Umoja has twelve members. So far each name needed its own variable: `member1`, `member2`, and so on. Then Musa joined, and you had to change the program in five places. Mama Atieno doesn't do that. She has one page called "Members", and she writes a new name at the bottom.

Today you get that page. It's called a list, and you'll use it nearly every day from now on.

## What you'll use

A **list** keeps many values in order, under one name. Square brackets around it, commas between:

```python
members = ["Atieno", "Ouma", "Njeri"]
print(members)
print(len(members))
```

```output
['Atieno', 'Ouma', 'Njeri']
3
```

`len` counts the things in a list, as it counted letters on Day 3. An empty list is `[]`, and its length is 0.

### Getting one out

Each thing in a list has a number, its **index**. **The first one has index 0:**

```text
index      0          1         2
      ["Atieno",   "Ouma",   "Njeri"]
```

```python
members = ["Atieno", "Ouma", "Njeri"]
print(members[0])
print(members[2])
```

```output
Atieno
Njeri
```

Think of the index as "how many are in front of it". In front of the first there are none. So with three members, the last index is 2, one less than the length. Ask for more, and Python stops:

```python
members = ["Atieno", "Ouma", "Njeri"]
print(members[3])
```

```output
IndexError: list index out of range
```

### Changing it

```python
members = ["Atieno", "Oma", "Njeri"]
members[1] = "Ouma"
members.append("Kevin")
members.remove("Njeri")
print(members)
```

```output
['Atieno', 'Ouma', 'Kevin']
```

- `members[1] = ...` puts something else in that place.
- **`append`** adds one thing at the end.
- **`remove`** takes out the first thing that's equal to what you say. If it isn't there, you get a `ValueError`.

The dot means "do this **with** `members`". Both change the list itself and give nothing back, so don't write `members = members.append("Kevin")`. That puts `None` in `members` (Day 15).

### Questions about the whole list

```python
paid = [500, 500, 1500, 200]
print(sum(paid))
print(max(paid))
print(min(paid))
print(200 in paid)
```

```output
2700
1500
200
True
```

`sum` adds everything up. `max` and `min` find the biggest and smallest. `in` asks whether something is there. `sum([])` is 0, but `max([])` is an error: with nothing in the list, there is no biggest.

### Once for each

`for` (Day 10) works with a list directly. There's no need for `range` or an index:

```python
paid = [500, 200, 1500]
big = []
for amount in paid:
    if amount >= 500:
        big.append(amount)
print(big)
```

```output
[500, 1500]
```

Remember this shape: **start with an empty list, go through the old one, append what you want.** It solves half of all list problems.

## Predict first

```python
names = ["Halima", "Kevin"]
names.append("Musa")
names[0] = "Zawadi"
names.remove("Kevin")
print(names[1])
print(len(names))
```

<details>
<summary>What it prints</summary>

```output
Musa
2
```

After `append`: Halima, Kevin, Musa. Then Zawadi takes Halima's place. When Kevin goes, the others move up, so Musa is now at index 1.

</details>

## Steps

1. `changes.py`: a program without functions. The list is there. Under it, write three lines that change it: Musa joins at the end, Baraka leaves, and `Njerri` gets the right spelling, `Njeri`. The last line prints the list.
2. `members.py`, `seat(names, number)`: return the name in that seat. People count from 1, so `seat(names, 1)` is the first.
3. `members.py`, `at_least(amounts, limit)`: return a new list with the amounts that are `limit` or more, in the same order.
4. `members.py`, `summary(amounts)`: return one line about the payments, like this. For an empty list, return `Nobody has paid yet.`

   ```text
   4 paid, KES 2,700 together, the most was KES 1,500
   ```

5. Check your work:

   ```bash
   python course.py test 18
   ```

## The kata: The Longest Name

Njeri wants to know how wide the name column must be. In `kata.py`, `longest(names)` returns the longest name in a list. If two are equally long, return the one that comes first. An empty list gives an empty text, `""`.

`longest(["Musa", "Wanjiku", "Baraka"])` returns `"Wanjiku"`.

## When you're stuck

- **`IndexError: list index out of range`**: the index is too big. The last one is `len(names) - 1`.
- **`seat` is always one off**: people start at 1, Python at 0. Subtract 1.
- **`'NoneType' object has no attribute 'append'`** (the start of the line says `AttributeError`): earlier you wrote `names = names.append(...)`. Leave out the `names =`.
- **`ValueError: list.remove(x): x not in list`**: the name isn't there. Check the spelling and the capitals.
- **My function returns after the first one**: the `return` is indented too far and stands inside the loop. Move it left, in line with `for`.

## Check yourself

1. A list has 12 members. What's the index of the last one?
2. What's the difference between `names[0] = "Musa"` and `names.append("Musa")`?
3. What does `summary([])` do if you forget the empty list?

<details>
<summary>Answers</summary>

1. 11.
2. The first replaces the name at the front, and the list stays the same length. The second adds one at the end.
3. It crashes with a `ValueError`, because `max([])` has no answer. Always ask yourself: and what if the list is empty?

</details>

## Sources

- [Python tutorial: lists](https://docs.python.org/3/tutorial/introduction.html#lists)
- [Python tutorial: more on lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Python documentation: `max`](https://docs.python.org/3/library/functions.html#max)
