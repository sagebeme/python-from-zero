# Day 10: Once for Each

## The brief

After the meeting, Mama Atieno reads out every payment: "Five hundred. Five hundred and fifty. Five hundred." You type them in, and at the end she wants the total. You know how many there are, because she has counted the receipts first.

With `while` you could do it, and you'd have to count yourself. When you know how often something has to be done, there's a shorter way.

## What you'll use

### for and range

```python
for number in range(1, 5):
    print(f"Receipt {number}")
print("Finished")
```

```output
Receipt 1
Receipt 2
Receipt 3
Receipt 4
Finished
```

**`for`** does the indented lines once for each thing in a row of things. Each time round, the name after `for` (here `number`) is put on the next one. You don't add 1 yourself, and it can't run forever.

**`range(1, 5)`** gives the numbers from 1 up to, but **not including**, 5. That surprises everybody. To go from 1 to 12, write `range(1, 13)`. If the last number is in a variable, add one: `range(1, members + 1)`.

| You write | You get |
|---|---|
| `range(1, 5)` | 1, 2, 3, 4 |
| `range(4)` | 0, 1, 2, 3 (without a start, it begins at 0) |
| `range(0, 2000, 500)` | 0, 500, 1000, 1500 (in steps of 500) |

`range(4)` gives four numbers. So `for turn in range(4):` means "do this four times".

### Adding up in a loop

This pattern is in nearly every program that counts money. Start at 0 **before** the loop, add **inside** it, show the result **after** it.

```python
total = 0
for month in range(1, 4):
    total = total + 500
    print(f"After month {month}: {total}")
print(f"Total: KES {total:,}")
```

```output
After month 1: 500
After month 2: 1000
After month 3: 1500
Total: KES 1,500
```

| Time round | `month` | `total` before | `total` after |
|---|---|---|---|
| 1 | 1 | 0 | 500 |
| 2 | 2 | 500 | 1000 |
| 3 | 3 | 1000 | 1500 |

`total = total + 500` is so common that it has a short form: **`total += 500`**. It means exactly the same. From now on, we'll use both.

### Letter by letter

A text is a row of letters, so `for` can go through it:

```python
for letter in "Ali":
    print(letter)
```

```output
A
l
i
```

### for or while?

Use `for` when you know how many times, or when there's a row of things to go through. Use `while` when it depends on something that happens on the way, like a good answer (Day 9).

## Predict first

```python
total = 0
for number in range(1, 4):
    total += number
    if number == 2:
        print("two")
print(total)
print(number)
```

<details>
<summary>What it prints</summary>

```output
two
6
3
```

| Time round | `number` | `total` | Shown |
|---|---|---|---|
| 1 | 1 | 1 | |
| 2 | 2 | 3 | two |
| 3 | 3 | 6 | |

`range(1, 4)` stops before 4. After the loop, `number` still holds the last one, 3.

</details>

## Steps

1. `plan.py`: ask for a number of months. Then show how the savings grow, with 500 each month. For 3:

   ```text
   Month 1: KES 500
   Month 2: KES 1,000
   Month 3: KES 1,500
   ```

2. `payments.py`: ask how many payments there are. Then ask for each one, with its number in the question (`Payment 1: `, `Payment 2: ` and so on). At the end, print the total: `Total: KES 1,550`. If there are 0 payments, the total is `KES 0`.
3. `fix_me.py`: it asks for three fines and adds them up. Type 50, 100 and 50, and see what comes out. Trace it with a table: what does `total` hold at the start of each round?
4. Check your work:

   ```bash
   python course.py run 10 payments.py
   python course.py test 10
   ```

   You may trust that people type whole numbers today.

## The kata: Count the Vowels

In `kata.py`, count how many vowels (a, e, i, o, u) there are in `text`, capitals included. For `Umoja Savings Group`, print:

```text
7 vowels
```

You have everything you need: a loop over letters, a counter, and `in` from Day 8.

## When you're stuck

- **The last one is missing**: `range` stops before its second number. Add 1.
- **The total is only the last amount**: the line `total = 0` is inside the loop, so it starts again each time round.
- **The total appears after every payment**: the `print` is indented, so it belongs to the loop. Take away the spaces in front.
- **`TypeError: 'str' object cannot be interpreted as an integer`**: `range` got text from `input`. Use `int()`.
- **`TypeError: unsupported operand type(s) for +=: 'int' and 'str'`**: the payment you're adding is still text.

## Check yourself

1. Which numbers does `range(2, 6)` give?
2. How do you do something exactly ten times?
3. What does `total += 50` mean?

<details>
<summary>Answers</summary>

1. 2, 3, 4 and 5.
2. `for turn in range(10):`. The numbers go from 0 to 9, and that's ten of them.
3. The same as `total = total + 50`.

</details>

## Sources

- [Python tutorial: `for` statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [Python tutorial: the `range()` function](https://docs.python.org/3/tutorial/controlflow.html#the-range-function)
