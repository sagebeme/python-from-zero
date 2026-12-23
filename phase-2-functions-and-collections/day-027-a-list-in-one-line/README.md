# Day 27: A List in One Line

## The brief

You've written the same four lines about twenty times: start with an empty list, loop, maybe an `if`, append. When Halima looked over your shoulder she asked: "Doesn't Python have something for that?" It does.

You'll see it in nearly every Python program from now on. Today you learn to read it, to write it, and to notice when four lines are better than one.

## What you'll use

Here's the shape you know:

```python
paid = [500, 200, 1500]
with_interest = []
for amount in paid:
    with_interest.append(amount + amount * 10 // 100)
print(with_interest)
```

```output
[550, 220, 1650]
```

And the same as a **list comprehension**:

```python
paid = [500, 200, 1500]
with_interest = [amount + amount * 10 // 100 for amount in paid]
print(with_interest)
```

```output
[550, 220, 1650]
```

The square brackets say that a list comes out. Inside are the same parts in another order: **first what goes in, then the loop.** The empty list and the `append` are gone.

### With an `if`

An `if` at the end decides what's taken along:

```python
members = [
    {"name": "Njeri", "savings": 6000},
    {"name": "Kevin", "savings": 1500},
    {"name": "Halima", "savings": 4500},
]
print([member["name"] for member in members if member["savings"] >= 4000])
```

```output
['Njeri', 'Halima']
```

Read it in this order: **for** each member in members, **if** they have saved at least 4000, take the **name**. The beginning comes last when you read, and also when you write. Many people write the `for` part first and then go back to the front.

### Dictionaries and sets too

With curly brackets and a colon you get a dictionary. With curly brackets and no colon you get a set:

```python
names = ["Halima", "Kevin", "Musa"]
print({name: len(name) for name in names})
print({len(name) for name in ["Musa", "Njeri", "Kevin"]} == {4, 5})
```

```output
{'Halima': 6, 'Kevin': 5, 'Musa': 4}
True
```

### Without brackets of its own

`sum`, `max` and `join` can take the values one by one. Then you don't need the square brackets:

```python
members = [{"name": "Njeri", "savings": 6000}, {"name": "Kevin", "savings": 1500}]
print(sum(member["savings"] for member in members))
```

```output
7500
```

No list is made here. The values go straight into `sum`. It's called a **generator expression**, and Day 52 explains what's behind it.

### When not to

A comprehension is for **making a list, dictionary or set out of something**, when a reader understands it in one go. Use a normal loop when:

- you only want to **do** something, like printing or adding to a book. There's no list to make.
- there's more than one `for` or more than one condition, and you have to read it twice.
- you'd like to put a comment in the middle.

A long line isn't cleverer than four short ones. It's harder to mend.

## Predict first

```python
words = ["tea", "milk", "sugar"]
print([len(word) for word in words])
print([word for word in words if len(word) > 3])
print([word[0] for word in words if word != "milk"])
```

<details>
<summary>What it prints</summary>

```output
[3, 4, 5]
['milk', 'sugar']
['t', 's']
```

The first takes something from every word. The second takes the words themselves, but not all. The third does both.

</details>

## Steps

Members are dictionaries with `name`, `phone` and `savings`, as before. The first four go in `short.py`, each with one comprehension. The tests look for it.

1. `names_of(members)`: a list of all names.
2. `phones_below(members, amount)`: a list of the phone numbers of those who have saved less than `amount`. They'll get a reminder.
3. `phone_book(members)`: a dictionary. The key is the phone number, the value is the name.
4. `first_names(members)`: a **set** of first names. The first name is the first word of the name (Day 25).
5. `too_clever.py`: this one works, and nobody can read it. Rewrite `reminders` as a normal loop with good names. The result must stay the same. (It has an `x if condition else y` in it: that means `x` when the condition is true, otherwise `y`. You won't need it.)
6. Check your work:

   ```bash
   python course.py test 27
   ```

## The kata: Everybody Shakes Hands

At the first meeting of the year, everyone shakes hands with everyone else, once. In `kata.py`, `handshakes(names)` returns a list of tuples with all the pairs. The one who's earlier in the list comes first.

`handshakes(["Halima", "Kevin", "Njeri"])` returns `[("Halima", "Kevin"), ("Halima", "Njeri"), ("Kevin", "Njeri")]`.

Each person shakes hands with those **after** them in the list. Start with loops. Whether you turn it into a comprehension is up to you. For the 12 members, there should be 66 handshakes.

## When you're stuck

- **`SyntaxError: invalid syntax`**: check the order: what you want, `for ... in ...`, and `if` at the end.
- **`NameError: name 'member' is not defined`**: the name at the front and the name after `for` must be the same.
- **My list is full of `None`**: you have `append(...)` or `print(...)` at the front. Put only the value there.
- **I get a set and wanted a dictionary**: the `key: value` with the colon is missing.
- **The test says it wants a comprehension**: your loop may be right, but today is for practising the short form.

## Check yourself

1. Write as a normal loop: `big = [a for a in amounts if a > 1000]`.
2. What's wrong with `[print(name) for name in names]`?
3. Two members have the same first name. How many entries does `first_names` have for them?

<details>
<summary>Answers</summary>

1. `big = []`, then `for a in amounts:`, in it `if a > 1000:`, in that `big.append(a)`.
2. It prints, but it also builds a useless list of `None`s. A normal `for` loop says what you mean.
3. One. A set keeps nothing twice.

</details>

## Sources

- [Python tutorial: list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [Python tutorial: dictionaries, with comprehensions](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Python reference: displays for lists, sets and dictionaries](https://docs.python.org/3/reference/expressions.html#displays-for-lists-sets-and-dictionaries)
