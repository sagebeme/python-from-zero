# Day 21: Pairs and Packets

## The brief

Njeri keeps two lists: one with names, one with amounts. The third name belongs to the third amount. On Saturday she removed a name from the first list and forgot the second. From then on, everybody had somebody else's money.

What belongs together should stay together. Today you put values into small packets, open them again in one move, and write functions that return two answers at once.

## What you'll use

A **tuple** is a small packet of values in a fixed order. Round brackets, commas between:

```python
payment = ("Halima", 1500)
print(payment)
print(payment[0])
print(len(payment))
```

```output
('Halima', 1500)
Halima
2
```

It looks like a list, and indexes work the same way. But a tuple **can't be changed**. There's no `append`, and this stops the program:

```python
payment = ("Halima", 1500)
payment[1] = 9000
```

```output
TypeError: 'tuple' object does not support item assignment
```

When do you use which? A **list** is for many things of the same kind, as many as come along: all members. A **tuple** is for a few things that form one fact: who, and how much. Nobody can lose half of it by accident.

### Unpacking

`payment[0]` and `payment[1]` don't say much. Give each part a name, in one line:

```python
payment = ("Halima", 1500)
name, amount = payment
print(name)
print(amount)
```

```output
Halima
1500
```

This is **unpacking**. There must be as many names on the left as there are values in the packet. It works in a `for` line too, and a list of tuples is a fine way to keep payments:

```python
payments = [("Halima", 1500), ("Kevin", 500)]
for name, amount in payments:
    print(f"{name}: KES {amount:,}")
```

```output
Halima: KES 1,500
Kevin: KES 500
```

That's also what `enumerate` did yesterday. In each round it hands you a packet: the number and the value.

### Returning two things

A function can return a packet. The brackets aren't needed, the comma makes the tuple:

```python
def to_hours(minutes):
    return minutes // 60, minutes % 60


hours, rest = to_hours(135)
print(f"The meeting took {hours} h {rest} min")
```

```output
The meeting took 2 h 15 min
```

### Closing the zip

**`zip`** joins two lists like the two sides of a zip: first with first, second with second.

```python
names = ["Halima", "Kevin"]
amounts = [1500, 500]
print(list(zip(names, amounts, strict=True)))
```

```output
[('Halima', 1500), ('Kevin', 500)]
```

`zip` hands out one packet at a time, which is what a `for` loop wants. `list(...)` around it collects them all in a list.

**Always write `strict=True`.** Without it, `zip` stops quietly at the end of the shorter list. The last person's money disappears, and nobody is told. With it, you get a `ValueError` when the lengths differ. A program that stops is better than one that loses money.

## Predict first

```python
a = "tea"
b = "milk"
a, b = b, a
print(a)
print(b)
```

<details>
<summary>What it prints</summary>

```output
milk
tea
```

Python first makes the packet on the right, `("milk", "tea")`, and then unpacks it to the left. So two values change places in one line. With `a = b` and then `b = a`, both would be `milk`.

</details>

## Steps

All in `pairs.py`:

1. `loan_cost(amount)`: return two things: the interest (10 percent, whole shillings) and the total to pay back.
2. `share(amount, people)`: return what each person gets in whole shillings, and what's left over.
3. `total_paid(payments, name)`: `payments` is a list of `(name, amount)` tuples. Return how much this person has paid in all. Unpack in the `for` line.
4. `pair_up(names, amounts)`: make that list of tuples out of Njeri's two lists. If the lists aren't equally long, it should stop with an error.
5. Check your work:

   ```bash
   python course.py test 21
   ```

## The kata: Most and Least

In `kata.py`, `most_and_least(payments)` gets a list of `(name, amount)` tuples. Return two names: who paid the most, and who paid the least. If two paid the same, the first one in the list counts. There's always at least one payment.

`most_and_least([("Kevin", 200), ("Halima", 1500), ("Njeri", 500)])` returns `("Halima", "Kevin")`.

## When you're stuck

- **`ValueError: too many values to unpack`** (or `not enough values to unpack`): the number of names on the left isn't the number of values in the packet.
- **`TypeError: 'int' object is not iterable`** or **`cannot unpack non-iterable int object`**: you're unpacking something that's a single number. Print it and see what it is.
- **`total_paid` gives me only the last payment**: write `total = total + amount`, not `total = amount`.
- **I print `zip(...)` and see something like `<zip object ...>`**: that's the machine that hands out packets. Put `list( )` around it.
- **My variable is `(500,)` instead of `500`**: there's a comma at the end of the line. The comma makes a tuple.

## Check yourself

1. You want to keep the names of everybody who comes today. List or tuple?
2. A function ends with `return low, high`. What does `answer = f()` put in `answer`?
3. `zip(["a", "b", "c"], [1, 2])` without `strict`. How many packets do you get?

<details>
<summary>Answers</summary>

1. A list. People keep arriving, so it has to grow.
2. A tuple with both values. `low, high = f()` would unpack it.
3. Two. `"c"` is dropped without a word.

</details>

## Sources

- [Python tutorial: tuples](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)
- [Python documentation: `zip`](https://docs.python.org/3/library/functions.html#zip)
- [Python FAQ: why are there separate tuple and list types?](https://docs.python.org/3/faq/design.html#why-are-there-separate-tuple-and-list-data-types)
