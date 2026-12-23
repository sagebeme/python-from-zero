# Day 16: The Usual Amount

## The brief

Nearly every payment in the book is 500 shillings. Typing `500` again and again is dull, and one day Njeri typed `5000`. Then there was Kevin's reminder. It said he owed 3 shillings and had 500 days to pay. Every number was right, but two had changed places.

Today your functions learn what's usual, and your calls learn to say which number is which.

## What you'll use

### Default values

A parameter can bring its own value along. It's used when the call doesn't give one. That's a **default value**:

```python
def contribution(name, amount=500):
    return f"{name} paid KES {amount:,}"


print(contribution("Halima"))
print(contribution("Achieng", 1000))
```

```output
Halima paid KES 500
Achieng paid KES 1,000
```

`name` has no default, so you must always give it. `amount` has one, so you may leave it out.

**Parameters with a default come last.** `def contribution(amount=500, name):` isn't allowed. If you could leave out the first one, Python couldn't tell which gap `"Halima"` belongs in.

### Named arguments

Read this call without looking at the function:

```text
reminder("Kevin", 500, 3)
```

Is that 500 shillings in 3 days, or 3 shillings in 500 days? You can say it in the call:

```python
def reminder(name, owes, days):
    return f"{name} owes KES {owes:,}. Please pay in {days} days."


print(reminder("Kevin", owes=500, days=3))
print(reminder("Kevin", days=3, owes=500))
```

```output
Kevin owes KES 500. Please pay in 3 days.
Kevin owes KES 500. Please pay in 3 days.
```

These are **named arguments** (the Python documentation says *keyword arguments*). With names, the order no longer matters. Arguments without a name are matched by their place, and they go first.

When should you use a name? When a reader couldn't guess. `contribution("Halima")` is clear. `fine_for(True, False)` is a riddle, and `fine_for(late=True)` isn't.

### You've met this before

`print` has defaults too. It puts a space between things and starts a new line at the end, because that's usual. Both can be changed, by name:

```python
print("Halima", "Kevin", "Njeri", sep=", ")
print("Loading", end="...")
print("done")
```

```output
Halima, Kevin, Njeri
Loading...done
```

### Skipping one in the middle

With several defaults, a name lets you change one and leave the others:

```python
def tea(cups=12, sugar=True, price=20):
    return f"{cups} cups, sugar: {sugar}, KES {cups * price}"


print(tea())
print(tea(price=25))
```

```output
12 cups, sugar: True, KES 240
12 cups, sugar: True, KES 300
```

## Predict first

```python
def cost(people, each=100, extra=0):
    return people * each + extra


print(cost(12))
print(cost(12, 50))
print(cost(extra=30, people=2))
```

<details>
<summary>What it prints</summary>

```output
1200
600
230
```

In the second call, 50 has no name, so it goes to the second place: `each`. In the third, `each` was left out, so it's the usual 100: `2 * 100 + 30`.

</details>

## Steps

1. `fix_me.py`: the two reminders are wrong. Leave the `return` line alone. Mend the first **call** with names, and give `days` a default of 7 so that the second call works.
2. `usual.py`, `contribution(name, amount)`: change the `def` line so that the amount is usually 500. Return `Halima paid KES 500`.
3. `usual.py`, `fine_for(late, absent)`: change the `def` line so that both are usually `False`. Return 100 for somebody absent (without telling the secretary), 50 for somebody late, otherwise 0. If a call says both, only the 100 counts.
4. `usual.py`, `each_month(amount, months, percent)`: what a loan costs each month. Usually 3 months and 10 percent. Add the interest, divide by the months, and round **up** to a whole shilling, so that the group never gets too little. `each_month(9000)` returns `3300`, and `each_month(1000)` returns `367`.
5. Check your work:

   ```bash
   python course.py test 16
   ```

## The kata: Dots in Between

In `kata.py`, `dotted(left, right, width, fill)` returns one line of a price list. The two texts sit at the ends with dots in between, so that the whole line is `width` characters long. Usually `width` is 30 and `fill` is `"."`. If the texts are too long, put one `fill` between them anyway.

`dotted("Halima", "500", width=20)` returns `Halima...........500`.

## When you're stuck

- **`SyntaxError: parameter without a default follows parameter with a default`**: move the ones with `=` to the end of the `def` line.
- **`SyntaxError: positional argument follows keyword argument`**: in a call, the arguments without a name go first.
- **`TypeError: contribution() got an unexpected keyword argument 'ammount'`**: the name in the call must be spelled like the parameter.
- **`TypeError: ... got multiple values for argument 'name'`**: you filled the first place and also wrote `name=`. Do one or the other.
- **`each_month(1000)` gives 366**: `//` rounds down. If `%` says something is left over, add 1.

## Check yourself

1. In `def f(a, b=2)`, which calls work: `f()`, `f(1)`, `f(1, 5)`, `f(b=5)`?
2. Does calling `contribution("Achieng", 1000)` change the default for the next call?
3. Why is `width=20` in the kata's example better than a plain `20`?

<details>
<summary>Answers</summary>

1. `f(1)` and `f(1, 5)`. The other two don't give a value for `a`, which has no default.
2. No. The next call without an amount uses 500 again.
3. `dotted("Halima", "500", 20)` works too, but a reader would have to look up what the 20 means.

</details>

## Sources

- [Python tutorial: default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)
- [Python tutorial: keyword arguments](https://docs.python.org/3/tutorial/controlflow.html#keyword-arguments)
- [Python documentation: `print`](https://docs.python.org/3/library/functions.html#print)
