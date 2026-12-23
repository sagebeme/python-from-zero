# Day 24: Who Is Missing?

## The brief

It's five past two. Njeri has the list of members and the list of who has signed in. She goes down the first with a pencil and looks for each name in the second. "Who is missing?" asks Mzee Ouma. "And who is on both lists? And why is Otieno there twice?"

Comparing two groups is tiring for people and easy for Python, once the names are in the right kind of container.

## What you'll use

A **set** is a bag of values with two rules: **nothing is in it twice, and there's no order.** You often make one from a list, with `set(...)`:

```python
signed_in = ["Otieno", "Halima", "Otieno", "Zawadi"]
print(len(signed_in))
print(len(set(signed_in)))
print("Halima" in set(signed_in))
```

```output
4
3
True
```

Otieno signed twice, but in the set he's there once.

You can write a set directly: `{"Halima", "Zawadi"}`. Curly brackets like a dictionary, but without colons. **An empty set is `set()`**, because `{}` is already an empty dictionary.

### Comparing two groups

This is what sets are for:

```python
members = {"Halima", "Kevin", "Njeri"}
present = {"Njeri", "Halima", "Guest"}
print(members - present)
print(present - members)
print(members & present == {"Halima", "Njeri"})
print(len(members | present))
```

```output
{'Kevin'}
{'Guest'}
True
4
```

| Sign | Name | What you get |
|---|---|---|
| `a - b` | **difference** | what's in `a` but not in `b` |
| `a & b` | **intersection** | what's in both |
| `a \| b` | **union** | what's in at least one of them |

With `-` the order matters, as it does with numbers. `members - present` are the missing members. `present - members` are the visitors.

The signs need a set on **both** sides. With lists, make sets first: `set(members) - set(present)`.

### No order means no order

Print a set with several names, and they may come in a different order each time you run the program. That's why the example above asks `==` instead of printing the set. Two sets are equal when the same things are in them.

It also means that `names[0]` doesn't work with a set. There is no first one.

If you want no doubles **and** the old order, walk through the list and use a set as your memory:

```python
numbers = [500, 700, 500, 200, 700]
seen = set()
in_order = []
for number in numbers:
    if number not in seen:
        seen.add(number)
        in_order.append(number)
print(in_order)
```

```output
[500, 700, 200]
```

**`add`** puts one thing in a set. (`append` is for lists: it means "at the end", and a set has no end.)

Why not ask `if number not in in_order`? That works too. But a list is searched from front to back, while a set knows the answer at once. With twelve members you won't notice. With a million payments you will.

## Predict first

```python
october = {"Halima", "Kevin"}
october.add("Kevin")
october.add("Musa")
print(len(october))
print(october - {"Halima", "Kevin", "Njeri"})
```

<details>
<summary>What it prints</summary>

```output
3
{'Musa'}
```

Kevin was in already, so adding him again changes nothing. And taking away Njeri, who was never there, is no problem.

</details>

## Steps

All in `who.py`. The parameters are **lists**, as Njeri types them, and sometimes a name is there twice:

1. `missing(members, present)`: return a **set** of the members who aren't there.
2. `every_time(october, november, december)`: three lists of who came. Return a set of those who came to all three.
3. `signed_twice(signed_in)`: return `True` if any name is in the list more than once, otherwise `False`. Compare two lengths.
4. `without_doubles(names)`: return a **list** without doubles, in the old order.
5. Check your work:

   ```bash
   python course.py test 24
   ```

## The kata: All Five Vowels

`set("tea")` is the set of its letters: `{"t", "e", "a"}`, in some order. In `kata.py`, `missing_vowels(word)` returns the set of the vowels `a e i o u` that are **not** in the word. Capitals count too: `Umoja` has a `u`. `word.lower()` gives you the word in small letters.

`missing_vowels("Umoja")` returns `{"e", "i"}`.

## When you're stuck

- **`TypeError: unsupported operand type(s) for -: 'list' and 'list'`**: lists can't be subtracted. Put `set( )` around both.
- **`AttributeError: 'dict' object has no attribute 'add'`**: you started with `{}`. An empty set is `set()`.
- **`TypeError: 'set' object is not subscriptable`**: you asked for `names[0]`. A set has no places.
- **My program prints another order every time**: that's normal for a set. If the order matters, use a list.
- **`missing` gives the visitors, not the missing members**: turn the two sides around.

## Check yourself

1. How do you find people who signed in but aren't members?
2. `len(names) == len(set(names))` is `False`. What do you know about `names`?
3. Should you keep a rota of who cooks when in a set?

<details>
<summary>Answers</summary>

1. `set(present) - set(members)`.
2. At least one name is in it more than once.
3. No. A rota is about the order, and a set has none. Use a list.

</details>

## Sources

- [Python tutorial: sets](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [Python documentation: set types](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
