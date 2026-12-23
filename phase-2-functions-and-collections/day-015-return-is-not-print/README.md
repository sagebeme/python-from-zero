# Day 15: Return Is Not Print

## The brief

Halima wants to borrow 9,000 shillings for her tailoring shop. You wrote a function that prints the interest, and it said `900`. Correct. "Good," says Mama Atieno. "Now add it to the loan." You wrote `9000 + interest(9000)`, and the program crashed.

The 900 was on the screen, where a person can read it. But the program itself never got it. Today is about that difference. Nearly everyone mixes the two up at first, so we'll look at it from several sides.

## What you'll use

**`print` shows a value to a person. `return` hands a value back to the program.**

Think of asking Kevin how much is in the box. If he shouts "4,500!" across the room, everybody hears it, and then it's gone. If he writes it on a paper and gives it to you, you can add it up, keep it, or show it to somebody.

This is shouting:

```python
def interest(amount):
    print(amount * 10 // 100)


answer = interest(9000)
print(answer)
```

```output
900
None
```

`900` appeared, because the function printed it. But what landed in `answer` is **`None`**, Python's word for "nothing here". A function without `return` always gives back `None`.

This is handing over the paper:

```python
def interest(amount):
    return amount * 10 // 100


answer = interest(9000)
print(answer)
print(9000 + answer)
```

```output
900
9900
```

Python works out `interest(9000)`, and then the call **is** the number 900. You can use it anywhere a number can stand. (`* 10 // 100` is 10 percent in whole shillings, as on Day 4.)

And if nobody prints it, you see nothing:

```python
def interest(amount):
    return amount * 10 // 100


interest(9000)
print("Done")
```

```output
Done
```

The 900 was handed back, and nobody took it. That isn't an error.

| | `print(900)` | `return 900` |
|---|---|---|
| Who gets it | the person at the screen | the line that called the function |
| Can the program use it afterwards? | no | yes |
| Does the function go on? | yes | no, it ends there |

**A good habit:** let functions work things out and `return` them. Print outside, at the bottom of the file.

### `return` ends the function

```python
def size(amount):
    if amount >= 10000:
        return "big"
    return "small"


print(size(12000))
print(size(500))
```

```output
big
small
```

For 12000, Python reaches the first `return` and leaves at once. It never sees the second. That's why no `else` is needed.

### One function can use another

```python
def double(amount):
    return amount * 2


def double_and_tea(amount):
    return double(amount) + 50


print(double_and_tea(500))
```

```output
1050
```

This works **because** `double` returns. If it printed, there'd be nothing to add 50 to.

## Predict first

```python
def fine(late):
    if late:
        return 50
        print("Late again!")
    print("On time.")


print(fine(True))
print(fine(False))
```

<details>
<summary>What it prints</summary>

```output
50
On time.
None
```

`Late again!` never appears: the function has already ended at `return 50`. The second call prints `On time.` itself, and then falls off the end without a `return`. So it gives back `None`, and that gets printed too.

</details>

## Steps

All of these **return**. None of them prints.

1. `fix_me.py`: `fine_for` shouts when it should hand over. Mend the function so that the program prints `Fines: KES 100` and nothing else.
2. `loans.py`, `interest(amount)`: 10 percent of the amount, in whole shillings.
3. `loans.py`, `to_repay(amount)`: the loan and its interest together. Use your `interest` function in it.
4. `loans.py`, `can_borrow(savings, amount)`: `True` if the amount is at most three times the savings, otherwise `False`.
5. Try them at the bottom of the file, for example `print(to_repay(9000))`. Then check:

   ```bash
   python course.py test 15
   ```

## The kata: The Fourth Month

A loan is paid back within three months. After that, 200 shillings are added for each month that begins. In `kata.py`, `late_fine(month)` gets the month the loan is in: 1 is the first month, 4 means the fourth has begun. Return the whole fine so far.

Months 1, 2 and 3 return `0`. Month 4 returns `200`, month 5 returns `400`.

## When you're stuck

- **`TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'`**: `NoneType` means one side is `None`. A function you used there prints when it should return.
- **The word `None` appears on the screen**: you wrote `print(f())`, and `f` has no `return`.
- **The test says `the function gave back None`**: there's no `return`, or Python never reached it. The number you see on the screen doesn't count.
- **I run the file and see nothing**: that's right for a function that returns. Put `print( )` around the call at the bottom.
- **`can_borrow` returns the text `"True"`**: `True` without quotes is the value. `return amount <= limit` gives it to you directly.

## Check yourself

1. What does a function give back when it has no `return`?
2. `x = print("Karibu")`. What is in `x`?
3. A function has `return 5` and, on the next line, `return 6`. What do you get?

<details>
<summary>Answers</summary>

1. `None`.
2. `None`. `print` is a function too. It shows the text and gives nothing back.
3. `5`. The function ends at the first `return` it reaches.

</details>

## Sources

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python reference: the `return` statement](https://docs.python.org/3/reference/simple_stmts.html#the-return-statement)
- [Python documentation: `None`](https://docs.python.org/3/library/constants.html#None)
