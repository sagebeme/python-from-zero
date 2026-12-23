# Day 9: Until It's Right

## The brief

"How many members came?" asked your program. Njeri typed `nine`, and it fell over with a `ValueError`. She tried again and typed 90 in place of 9. This time it believed her, and expected 45,000 shillings.

A person would have said "Sorry, how many?" and asked again, as often as needed. Today your program learns to do that.

## What you'll use

### while

**`while`** is like an `if` that comes back. As long as the answer to its question is yes, Python does the indented lines, goes back up, and asks again. Going round like this is called a **loop**.

```python
saved = 0
while saved < 1500:
    saved = saved + 500
    print(saved)
print("Enough")
```

```output
500
1000
1500
Enough
```

Trace it. Now the table has one row for each time round:

| Time round | `saved < 1500`? | `saved` after the loop's lines |
|---|---|---|
| 1 | 0 < 1500, yes | 500 |
| 2 | 500 < 1500, yes | 1000 |
| 3 | 1000 < 1500, yes | 1500 |
| 4 | 1500 < 1500, no | stop, and go on below the loop |

The question is asked only at the top, before each round. If it's false the very first time, the lines never run at all.

### Loops that never end

Something inside the loop has to change the answer one day. If nothing does, the loop runs forever:

```text
saved = 0
while saved < 1500:
    print(saved)
```

`saved` stays 0. If this happens to you, your computer isn't broken. Click in the terminal and press **`Ctrl` and `C`** together. Python stops with a message that ends in `KeyboardInterrupt`, which only means that you interrupted it.

### Is it a number?

Text has a method that tells you whether it's made of digits only:

```pycon
>>> "9".isdigit()
True
>>> "nine".isdigit()
False
>>> "-5".isdigit()
False
>>> "12.5".isdigit()
False
>>> "".isdigit()
False
```

A minus or a point isn't a digit, and empty text has none. For money and for counting people, that's exactly what we want. If `isdigit()` says yes, `int()` is safe.

### Ask, check, ask again

```python
answer = input("How many members came? ")
while not answer.isdigit():
    print("Please type a whole number.")
    answer = input("How many members came? ")
came = int(answer)
```

Read the second line aloud: "while the answer is not digits". Inside the loop we ask again, and put the new answer on the **same** name. That's what changes and lets the loop end.

### break

Sometimes it's easier to go round forever and jump out at the right moment. **`break`** leaves the loop at once:

```python
while True:
    answer = input("How many members came? ")
    if answer.isdigit():
        break
    print("Please type a whole number.")
came = int(answer)
```

This does the same, and the question is written only once. `while True` never says no by itself, so there has to be a `break`.

## Predict first

```python
box = 1000
rounds = 0
while box > 0:
    box = box - 400
    rounds = rounds + 1
print(box, rounds)
```

<details>
<summary>What it prints</summary>

```output
-200 3
```

| Time round | `box > 0`? | `box` | `rounds` |
|---|---|---|---|
| 1 | yes | 600 | 1 |
| 2 | yes | 200 | 2 |
| 3 | yes | -200 | 3 |
| 4 | no | | |

At the third time, 200 is still more than 0, so 400 is taken away once more. Nobody checks in the middle of the lines. And with `while box != 0` it would never end, because `box` jumps past 0.

</details>

## Steps

1. `came.py`: ask how many members came. Umoja has 12 members, so accept only a whole number from 0 to 12. For anything else, print `Please type a whole number from 0 to 12.` and ask again. When it's right, print `9 members came.`

   You need two checks: is it digits, and is it at most 12? Which one has to come first? (Day 8: with `and`, Python doesn't look at the right side if the left one is false.)
2. `goal.py`: ask for an amount somebody wants to save. They put in 500 at each meeting. Count with a loop how many meetings it takes, and print `That takes 20 meetings.` (for 10000). For 9800 it's 20 too, because after 19 meetings it isn't enough yet.
3. `fix_me.py`: Halima owes 9,900 and pays back 3,300 each month. The program should print `Paid back in 3 months.` Run it, wait a little, and press `Ctrl` and `C`. Then trace two rounds on paper.
4. Check your work:

   ```bash
   python course.py run 9 came.py
   python course.py test 9
   ```

## The kata: The Open Box

In `kata.py`, members put money in the box and Mama Atieno types each amount. When she types `done`, print how many payments there were and the total:

```text
3 payments, KES 1,250
```

If she types anything else that isn't a whole number, print `I don't understand that.` and go on asking. That line doesn't count as a payment.

## When you're stuck

- **The same line fills the screen**: press `Ctrl` and `C`. Then ask: which line inside the loop should change the answer to the question?
- **It asks again and again, even when I type 9**: inside the loop you put the new answer on a different name. Or the `break` is missing.
- **`ValueError: invalid literal for int()`**: `int()` runs before the check. Check the text with `isdigit()` first.
- **It stops after the first round**: is the `break` indented under the `if`, or only under the `while`?
- **`NameError` for a counter**: give it a start before the loop, like `meetings = 0`. Not inside, or it starts again each time.
- **A test says "was still running after 10 seconds"**: your loop never ends for that answer.

## Check yourself

1. When does Python check the question of a `while`?
2. How often do the lines in `while 5 < 3:` run?
3. Why does `int(answer) <= 12 and answer.isdigit()` crash when somebody types `nine`?

<details>
<summary>Answers</summary>

1. Before each round, at the top. Not in the middle.
2. Never. The answer is no the first time.
3. Python reads from left to right, so `int("nine")` comes first and fails. With `answer.isdigit()` on the left, Python stops there and never tries `int`.

</details>

## Sources

- [Python tutorial: first steps towards programming, with a `while` loop](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming)
- [Python documentation: the `while` statement](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement)
- [Python documentation: `isdigit`](https://docs.python.org/3/library/stdtypes.html#str.isdigit)
