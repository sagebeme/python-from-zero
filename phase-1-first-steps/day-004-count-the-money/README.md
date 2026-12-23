# Day 4: Count the Money

## The brief

At the end of the year Umoja has 10,000 shillings left over, and shares them between its 12 members. Kevin took out his phone and announced: "Everybody gets 833.3333333." Mama Atieno looked at him. "And who has a third of a shilling in their pocket?"

She wants two answers: how many whole shillings each person gets, and how many are left in the box. Python has a sign for each.

## What you'll use

### Two kinds of numbers

- A whole number, like `500`, is an **int** (short for integer).
- A number with a point, like `0.5`, is a **float** (the point can "float" to different places).

```pycon
>>> 12 * 500
6000
>>> 6000 / 12
500.0
>>> 10000 / 12
833.3333333333334
```

`/` divides, and it **always** gives a float, even when the answer is a whole number.

### Sharing like people do

```pycon
>>> 10000 // 12
833
>>> 10000 % 12
4
```

- **`//`** divides and keeps only the whole part: everybody gets 833.
- **`%`** gives what's left over: 4 shillings stay in the box. (It has nothing to do with percent, although it's the same sign.)

You can check it: 12 times 833 is 9,996, and 4 more makes 10,000. No shilling is lost.

### Why money isn't kept in floats

```pycon
>>> 0.1 + 0.2
0.30000000000000004
```

That's not a fault in Python. You can't write one third exactly with a point: 0.3333 never ends, so you stop somewhere. A computer counts in twos and not in tens, and for it, 0.1 is one of those numbers that never end. It stores something very, very close.

For the length of a room, very close is good enough. For money it isn't. Small errors add up, and one day the book and the box don't agree. So here's a rule for the whole course: **money is whole shillings, and always an int.** When you divide money, use `//` and `%`.

### What's worked out first

As in school, `*`, `/`, `//` and `%` come before `+` and `-`. Brackets come before everything.

```pycon
>>> 500 + 500 * 2
1500
>>> (500 + 500) * 2
2000
```

If you're not sure, add brackets. They cost nothing, and the next reader is thankful.

For a percentage, multiply first and divide after. 10 percent of 9,000 is:

```pycon
>>> 9000 * 10 // 100
900
```

### Money that's easy to read

Inside the gap of an f-string, add `:,` after the name. Python then puts a comma between the thousands.

```python
box = 1234500
print(f"KES {box:,}")
```

```output
KES 1,234,500
```

The comma is only for showing. In your program you write `1234500`, never `1,234,500`. KES is the short name of the Kenyan shilling.

## Predict first

Trace this one: a table with `left` and `hundreds`.

```python
left = 780
hundreds = left // 100
left = left % 100
print(hundreds, left)
print(left / 10)
```

<details>
<summary>What it prints</summary>

```output
7 80
8.0
```

| Line | `left` | `hundreds` |
|---|---|---|
| 1 | 780 | (not there yet) |
| 2 | 780 | 7 |
| 3 | 80 | 7 |

The last line shows `8.0` and not `8`, because `/` always gives a float.

</details>

## Steps

1. `box.py`: four names are there. Work out the money and print it, with commas:

   ```text
   Contributions: KES 6,000
   Fines: KES 100
   Total: KES 6,100
   ```

2. `share.py`: share the `pot` between the `members`:

   ```text
   Each member gets KES 833
   Left in the box: KES 4
   ```

3. `fix_me.py`: the average of 500, 600 and 400 is 500, but the program says 1,233. An **average** is everything added up, divided by how many there are. What did Python work out first?
4. Check your work:

   ```bash
   python course.py run 4 box.py
   python course.py test 4
   ```

## The kata: Notes from the Bank

Mama Atieno takes `amount` out of the bank and wants as few notes as possible, starting with the biggest. In `kata.py`, print how many notes of 1,000, of 500 and of 200 she gets, and what's left over. For 3,780:

```text
1000 notes: 3
500 notes: 1
200 notes: 1
Left over: KES 80
```

Look at "Predict first" again. After you've taken out the big notes, `%` tells you what you still have to share out.

## When you're stuck

- **It prints `833.3333333333334` or `500.0`**: you used `/`. For money it's `//`.
- **A strange result with brackets, like `(1, 500)`**, or a `SyntaxError` about leading zeros: you wrote a comma in a number, like `1,500` or `1,050`. Write `1500` and `1050`.
- **The average is much too big**: only the last number was divided. Put the sum in brackets.
- **`ZeroDivisionError`**: something was divided by 0. Nobody can share between no people, and Python can't either.
- **The comma isn't shown**: it's `{box:,}`, with a colon before the comma, inside the curly brackets.

## Check yourself

1. What do `17 // 5` and `17 % 5` give?
2. Is `6000 / 12` an int?
3. An M-Pesa message says `Ksh500.00`. Which value do you store?

<details>
<summary>Answers</summary>

1. 3 and 2. Five goes into seventeen three times, and two are left.
2. No. It gives `500.0`, a float. `6000 // 12` gives the int `500`.
3. The int `500`. The `.00` is only how the message shows it.

</details>

## Sources

- [Python tutorial: numbers](https://docs.python.org/3/tutorial/introduction.html#numbers)
- [Python tutorial: floating-point arithmetic, issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html)
- [Python documentation: the format specification](https://docs.python.org/3/library/string.html#format-specification-mini-language)
