# Day 26: Put Them in Order

## The brief

At the end of the year Mama Atieno reads out the members by savings, the most first. Last year she did it by hand on the back of an envelope. Two members had saved the same, and there was a discussion about who should be read first. "By name," decided Mzee Ouma. "Then nobody can complain."

Today Python does the sorting, and you tell it what to sort by.

## What you'll use

**`sorted`** takes a list and returns a new one in order. The old one stays as it was:

```python
paid = [500, 1500, 200]
print(sorted(paid))
print(sorted(paid, reverse=True))
print(paid)
```

```output
[200, 500, 1500]
[1500, 500, 200]
[500, 1500, 200]
```

There's also `paid.sort()`. It changes the list itself and gives back `None`, like `append`. When in doubt, use `sorted`.

Text is sorted by the alphabet, but **all capitals come before all small letters**:

```python
names = ["Zawadi", "achieng", "Musa"]
print(sorted(names))
print(sorted(names, key=str.lower))
```

```output
['Musa', 'Zawadi', 'achieng']
['achieng', 'Musa', 'Zawadi']
```

### Sort by what?

That's what `key` is for. You give it a **function**. `sorted` calls it once for each thing, and sorts by the answers. The things themselves don't change. `str.lower` above is the `lower` you know from yesterday, handed over as a function.

Note that there are no brackets after it. You don't call it, you hand it over, and `sorted` does the calling (Day 14: no brackets, no call).

For members, write your own:

```python
def savings_of(member):
    return member["savings"]


members = [
    {"name": "Njeri", "savings": 6000},
    {"name": "Kevin", "savings": 1500},
    {"name": "Halima", "savings": 4500},
]
for member in sorted(members, key=savings_of):
    print(member["name"])
```

```output
Kevin
Halima
Njeri
```

### A function without a name

`savings_of` is used once, in one place. For such tiny functions there's a short form, **`lambda`**:

```python
members = [{"name": "Njeri", "savings": 6000}, {"name": "Kevin", "savings": 1500}]
print(sorted(members, key=lambda member: member["savings"])[0])
```

```output
{'name': 'Kevin', 'savings': 1500}
```

Read `lambda member: member["savings"]` as "given a member, return their savings". Before the colon is the parameter, after it is what's returned. There's no `def`, no name and no `return`. If it doesn't fit on one short line, write a normal function.

`max` and `min` take a `key` as well: `max(members, key=lambda m: m["savings"])` is the member who has saved the most.

### When two are equal

Let the key return a **tuple**. Python compares the first parts. Only when they're equal does it look at the second:

```python
results = [("Musa", 500), ("Kevin", 700), ("Baraka", 500)]
print(sorted(results, key=lambda pair: (pair[1], pair[0])))
```

```output
[('Baraka', 500), ('Musa', 500), ('Kevin', 700)]
```

Now the hard one: the **most** first, but equal ones from A to Z. `reverse=True` turns everything around, the names too. The trick is a minus sign. The biggest number becomes the smallest:

```python
results = [("Musa", 500), ("Kevin", 700), ("Baraka", 500)]
print(sorted(results, key=lambda pair: (-pair[1], pair[0])))
```

```output
[('Kevin', 700), ('Baraka', 500), ('Musa', 500)]
```

If you give no second part, equal ones keep the order they had before. Sorting in Python never shuffles them.

## Predict first

```python
numbers = ["100", "20", "3"]
print(sorted(numbers))
print(sorted(numbers, key=int))
```

<details>
<summary>What it prints</summary>

```output
['100', '20', '3']
['3', '20', '100']
```

These are texts, in quotes. Texts are compared letter by letter, and `"1"` comes before `"2"`. With `key=int` they're compared as numbers. The result still holds the texts.

</details>

## Steps

1. `fix_me.py`: it should print the names in order, and then how many there are. Find out where the `None` comes from, and mend one line.
2. `order.py`, `by_name(members)`: return a new list of the members from A to Z. `achieng` with a small letter belongs before `Musa`.
3. `order.py`, `by_savings(members)`: the most first. Equal savings are ordered by name, from A to Z.
4. `order.py`, `top(members, count)`: the **names** of the first `count` from `by_savings`.
5. Check your work:

   ```bash
   python course.py test 26
   ```

## The kata: By Family Name

In the official register, people are listed by their last name. In `kata.py`, `by_last_name(names)` returns the full names sorted by the last word. If two have the same last name, the whole name decides.

`by_last_name(["Halima Yusuf", "Zawadi Ali", "Musa Hassan"])` returns `["Zawadi Ali", "Musa Hassan", "Halima Yusuf"]`.

## When you're stuck

- **`TypeError: 'NoneType' object is not iterable`**, or a `None` where your list should be: you kept the result of `.sort()`. It has none. Use `sorted`.
- **`TypeError: '<' not supported between instances of 'dict' and 'dict'`**: Python doesn't know which of two members is smaller. Say so with `key=`.
- **`TypeError` about a missing argument in my key function**: you wrote `key=savings_of()`. Leave out the brackets.
- **The equal ones are in the wrong order**: `reverse=True` turns the names around too. Use the minus sign and no `reverse`.
- **`TypeError: bad operand type for unary -: 'str'`**: the minus sign works only for numbers. Put it before the savings, not the name.

## Check yourself

1. What's the difference between `sorted(names)` and `names.sort()`?
2. Write a `lambda` that sorts words by their length.
3. Why does `sorted(["Kevin", 500])` stop with an error?

<details>
<summary>Answers</summary>

1. `sorted` gives back a new list. `sort` changes `names` itself and gives back `None`.
2. `sorted(words, key=lambda word: len(word))`. Or shorter: `key=len`, because `len` is already a function that does this.
3. There's no answer to whether a text is smaller than a number, so you get a `TypeError`.

</details>

## Sources

- [Python documentation: sorting techniques](https://docs.python.org/3/howto/sorting.html)
- [Python tutorial: lambda expressions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions)
- [Python documentation: `sorted`](https://docs.python.org/3/library/functions.html#sorted)
