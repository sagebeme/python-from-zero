# Day 11: Loops in Loops

## The brief

New members always ask Mama Atieno the same thing: "What if two of us pay for three months? And three of us for two?" She'd like a table for the wall, with members down the side and months along the top, so that they can look it up themselves.

A table has rows, and each row has cells. That's a loop, with another loop inside it.

## What you'll use

### Staying on the same line

After each `print`, Python starts a new line. With **`end=""`** you tell it not to:

```python
for chair in range(3):
    print("[ ]", end="")
print()
print("That was one row.")
```

```output
[ ][ ][ ]
That was one row.
```

`end` is what comes after the text. Normally it's a new line. Here it's nothing. The `print()` with nothing in it finishes the row (Day 1).

### A loop inside a loop

```python
for row in range(1, 3):
    for chair in range(1, 4):
        print(f"{row}-{chair} ", end="")
    print()
```

```output
1-1 1-2 1-3 
2-1 2-2 2-3 
```

The outer loop takes row 1. Then the inner loop runs **completely**, with chairs 1, 2 and 3. Only then does the outer loop go on to row 2, and the inner one starts again from the beginning. Think of a clock: the big hand goes all the way round before the small hand gets to the next hour.

| `row` | `chair` | What happens |
|---|---|---|
| 1 | 1 | shows `1-1` |
| 1 | 2 | shows `1-2` |
| 1 | 3 | shows `1-3` |
| 1 | | the inner loop is finished, `print()` ends the line |
| 2 | 1 | shows `2-1` |
| 2 | 2 | shows `2-2` |
| 2 | 3 | shows `2-3` |
| 2 | | `print()` ends the line |

**The spaces in front decide everything.** With 8 spaces, a line belongs to the inner loop and runs six times here. With 4 spaces it belongs to the outer loop and runs twice. With none, it runs once, at the end.

### Columns that line up

Numbers in a table should stand under each other. In an f-string, `:>8` means "make it 8 characters wide, and push it to the right". `:<8` pushes it to the left. You can add the comma for thousands after it (Day 4).

```python
print(f"{'Halima':<10}{500:>8,}")
print(f"{'Mama Atieno':<10}{12500:>8,}")
print(f"{'Musa':<10}{1500:>8,}")
```

```output
Halima         500
Mama Atieno  12,500
Musa         1,500
```

The second line sticks out: `Mama Atieno` has 11 letters, and the space was only 10 wide. Python never cuts anything off. Choose a width that's big enough for the longest one.

## Predict first

```python
for a in range(1, 4):
    for b in range(a):
        print("*", end="")
    print(a)
```

<details>
<summary>What it prints</summary>

```output
*1
**2
***3
```

The inner loop uses the outer one's `a`. In the first round it runs once, then twice, then three times. `print(a)` has 4 spaces, so it belongs to the outer loop. It shows the number and ends the line.

</details>

## Steps

1. `chairs.py`: draw the chairs for the meeting, `rows` rows with `chairs` in each. Every row starts with its number, and every chair has its number in it. For 3 rows of 4:

   ```text
   Row 1: [1][2][3][4]
   Row 2: [1][2][3][4]
   Row 3: [1][2][3][4]
   ```

2. `table.py`: Mama Atieno's table. A row for each number of members, a column for each number of months. In each cell is what they pay together: members times months times 500. With 4 members and 3 months:

   ```text
           1       2       3
   1     500   1,000   1,500
   2   1,000   2,000   3,000
   3   1,500   3,000   4,500
   4   2,000   4,000   6,000
   ```

   The first column is 1 wide, and the others are 8 wide. Begin with the top line: print one space with `end=""`, then the months in a loop, then `print()`. Look at it before you go on to the rows.
3. `fix_me.py`: it should show a times table with three rows of five numbers. All the numbers are under each other. One line has the wrong number of spaces in front.
4. Check your work:

   ```bash
   python course.py run 11 table.py
   python course.py test 11
   ```

## The kata: Everybody Shakes Hands

At the start of a meeting, everybody shakes hands with everybody else, once. In `kata.py`, print each pair of members by number, and then how many handshakes that is. For 4 members:

```text
1 and 2
1 and 3
1 and 4
2 and 3
2 and 4
3 and 4
6 handshakes
```

Nobody shakes their own hand, and `2 and 1` is the same handshake as `1 and 2`. Where does the inner loop have to start? When it works, find out how many there are for all 12 members.

## When you're stuck

- **Everything is on one line**: the `print()` that ends the row is missing, or it has no spaces in front and runs only once.
- **Every cell is on its own line**: `end=""` is missing, or the `print()` is indented too far.
- **The table is crooked**: every cell needs the same width, in the top line too.
- **`IndentationError: unindent does not match any outer indentation level`**: count the spaces. Use 4, 8, 12, never 5 or 7.
- **Too many rows or columns**: `range` again. For 1 to `members` it's `range(1, members + 1)`.

## Check yourself

1. An outer loop goes round 12 times, and the inner one 3 times. How often do the inner lines run?
2. What does `print()` do at the end of a row?
3. What does `f"{7:>3}"` give?

<details>
<summary>Answers</summary>

1. 36 times. The inner loop runs completely, each time round the outer one.
2. It ends the line, so that the next row starts on a new one.
3. Two spaces and a 7: three characters in all.

</details>

## Sources

- [Python documentation: `print` and its `end`](https://docs.python.org/3/library/functions.html#print)
- [Python tutorial: fancier output formatting](https://docs.python.org/3/tutorial/inputoutput.html#fancier-output-formatting)
- [Python documentation: the format specification](https://docs.python.org/3/library/string.html#format-specification-mini-language)
