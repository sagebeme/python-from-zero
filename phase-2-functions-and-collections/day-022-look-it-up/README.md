# Day 22: Look It Up

## The brief

"What's Halima's number?" You have a list of names and a list of numbers, so you count: Halima is fifth, so her number is the fifth. Mama Atieno takes out her small address book, opens it at H, and reads it out before you've finished counting.

She looks things up by name, not by place. Today you learn to do that too. Along with the list, this is the most useful thing in Python. Take your time with it.

## What you'll use

A **dictionary** is an address book. Each entry has two parts: a **key**, which you look up, and a **value**, which you find there.

```python
phones = {"Halima": "0700000105", "Kevin": "0700000104"}
print(phones["Halima"])
print(len(phones))
```

```output
0700000105
2
```

Curly brackets around it, a colon between key and value, a comma between entries. To look something up, put the **key** in square brackets.

A list answers "what's in place 4?". A dictionary answers "what belongs to Halima?".

(The phone numbers are text, in quotes. Nobody adds them up, and a number would lose the 0 in front.)

### Adding and changing

Both look the same:

```python
savings = {"Halima": 4500}
savings["Kevin"] = 1500
savings["Halima"] = 5000
print(savings)
```

```output
{'Halima': 5000, 'Kevin': 1500}
```

If the key is new, you get a new entry. If it's there, its value is replaced. **Each key exists only once.** Values may repeat. Entries stay in the order in which they were added.

`del savings["Kevin"]` takes an entry out.

### When it isn't there

```python
savings = {"Halima": 4500}
print(savings["Musa"])
```

```output
KeyError: 'Musa'
```

A **`KeyError`** says: no such key. There are two ways to be careful. You can ask first with **`in`**, or use **`get`**, which has an answer ready for a missing key:

```python
savings = {"Halima": 4500}
print("Musa" in savings)
print(savings.get("Musa"))
print(savings.get("Musa", 0))
print(savings)
```

```output
False
None
0
{'Halima': 4500}
```

`get` gives `None` for a missing key, or the second value if you give one. Look at the last line: `get` only looks. It doesn't add Musa.

`in` looks at the keys only, never at the values.

### Going through all of it

**`items()`** hands you each entry as a packet of key and value, and you unpack it (Day 21):

```python
savings = {"Halima": 4500, "Kevin": 1500}
for name, amount in savings.items():
    print(f"{name} has KES {amount:,}")
print(sum(savings.values()))
```

```output
Halima has KES 4,500
Kevin has KES 1,500
6000
```

`values()` gives only the values. A plain `for name in savings:` gives only the keys.

### Counting

How often was each person late? Go through the list and keep a small tally for each name:

```python
late = ["Kevin", "Musa", "Kevin", "Kevin"]
counts = {}
for name in late:
    counts[name] = counts.get(name, 0) + 1
print(counts)
```

```output
{'Kevin': 3, 'Musa': 1}
```

Read the middle line slowly, from the right:

1. `counts.get(name, 0)`: how many has this name got so far? If it isn't there yet, 0.
2. `+ 1`: one more.
3. `counts[name] =`: write that down under the name.

| Round | `name` | `get` says | `counts` afterwards |
|---|---|---|---|
| 1 | Kevin | 0 | `{'Kevin': 1}` |
| 2 | Musa | 0 | `{'Kevin': 1, 'Musa': 1}` |
| 3 | Kevin | 1 | `{'Kevin': 2, 'Musa': 1}` |
| 4 | Kevin | 2 | `{'Kevin': 3, 'Musa': 1}` |

A dictionary can be changed from inside, like a list. So Day 19 counts here too: `=` doesn't copy it, and a function that changes it changes the caller's.

## Predict first

```python
prices = {"tea": 20, "milk": 60}
prices["tea"] = 25
prices["bread"] = 65
print(len(prices))
print(prices.get("sugar", 0))
print(65 in prices)
```

<details>
<summary>What it prints</summary>

```output
3
0
False
```

`tea` was there already, so only `bread` makes it longer. `sugar` is missing, so `get` answers 0. And 65 is a value, but `in` looks at the keys.

</details>

## Steps

All in `look_up.py`. Do them in this order, each is a small step on from the one before:

1. `phone_of(phones, name)`: return the number, or the text `not in the book`.
2. `report(savings)`: return a list of texts, one for each entry, like `Halima: KES 4,500`.
3. `count_late(names)`: return a dictionary that says how often each name is in the list.
4. `pay(savings, name, amount)`: add the amount to what this person has. A new person starts at 0. This changes `savings` itself and returns nothing.
5. Check your work:

   ```bash
   python course.py test 22
   ```

## The kata: Who Hosts Next?

The members voted on who hosts the next meeting. In `kata.py`, `winner(votes)` gets a list with one name for each vote. Return the name with the most votes. If two have the same number, the one who was named first in the list wins. If nobody voted, return `None`.

`winner(["Musa", "Zawadi", "Zawadi"])` returns `"Zawadi"`.

Count first, then look for the biggest count. That's two loops, one after the other.

## When you're stuck

- **`KeyError: 'Musa'`**: you're reading an entry that isn't there. Use `get`, or ask with `in` first. Check capitals too: `"musa"` is another key.
- **`ValueError: too many values to unpack`** in a `for` line: you forgot `.items()`.
- **Every count is 1**: the line doesn't use the old count. You need `counts.get(name, 0) + 1`.
- **`TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`**: `get(name)` without a second value gives `None`. Write `get(name, 0)`.
- **`pay` does nothing**: `amount = savings.get(name, 0) + amount` only changes a local name. The result has to go into `savings[name]`.

## Check yourself

1. What's the difference between `savings["Musa"]` and `savings.get("Musa")` when Musa isn't there?
2. You write `savings["Halima"] = 100` twice. How many entries for Halima are there?
3. Two members are both called Kevin. What goes wrong with names as keys, and what would be a better key?

<details>
<summary>Answers</summary>

1. The first stops with a `KeyError`. The second gives `None`, and the program goes on.
2. One. A key exists only once.
3. The second Kevin would overwrite the first. A phone number is better, because no two members share one. We'll use that from tomorrow.

</details>

## Sources

- [Python tutorial: dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Python tutorial: looping techniques](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques)
- [Python documentation: `dict`](https://docs.python.org/3/library/stdtypes.html#dict)
