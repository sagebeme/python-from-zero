# Day 20: Just These Three

## The brief

"What did Kevin pay at the last three meetings?" asks Mama Atieno. Not all of it, only the last three. And Njeri had a question of her own. She wrote a loop to throw out every zero in a list. It ran without an error, and one zero was still there.

Today you cut pieces out of lists, count along while you loop, and find out where Njeri's zero was hiding.

## What you'll use

### Counting from the end

A **negative index** counts from the back. `-1` is the last one, `-2` the one before it:

```python
paid = [500, 500, 0, 700, 600]
print(paid[-1])
print(paid[-2])
```

```output
600
700
```

You no longer need `paid[len(paid) - 1]`.

### A piece of a list

A **slice** is a piece, cut from one index up to another. It's written with a colon:

```python
paid = [500, 500, 0, 700, 600]
print(paid[1:3])
print(paid[:2])
print(paid[2:])
print(paid[-3:])
```

```output
[500, 0]
[500, 500]
[0, 700, 600]
[0, 700, 600]
```

**The start is included, the stop isn't.** `[1:3]` gives index 1 and 2. It's the same rule as `range(1, 3)`. Leave the start out, and it begins at the front. Leave the stop out, and it goes to the end. `[-3:]` reads as "from the third-last to the end".

A slice is always a **new list**, so the old one doesn't change. And slices are forgiving: `paid[:100]` gives you all there is, without an error. They work on text too: `"Halima"[:3]` is `"Hal"`.

### Counting along

Need the number **and** the value? **`enumerate`** hands you both, and `start=1` makes it count like people do:

```python
for number, name in enumerate(["Atieno", "Ouma", "Njeri"], start=1):
    print(f"{number}. {name}")
```

```output
1. Atieno
2. Ouma
3. Njeri
```

There are two names after `for`, because each round brings two things. More about that tomorrow.

### Don't change a list while you walk through it

This is Njeri's loop:

```python
paid = [500, 0, 0, 700]
for amount in paid:
    if amount == 0:
        paid.remove(amount)
print(paid)
```

```output
[500, 0, 700]
```

The loop keeps a finger on a place: index 0, then 1, then 2. At index 1 it finds a zero and removes it. Everything behind moves up one, so the second zero slides to index 1. But the finger has moved on to index 2. The second zero was never looked at.

There are two good ways out:

- Build a new list with what you want to **keep** (Day 18). This is nearly always the clearest.
- If the list itself must change, walk through a copy: `for amount in paid.copy():` (Day 19).

### One more list surprise

On Day 16 you gave parameters a usual value. **Never use a list for that.** `def add(name, names=[])` makes one list, once, when Python reads the `def`. Every call without `names` then shares it, and the names from earlier calls are still in there. Use `names=None`, and in the function: `if names is None: names = []`, on two lines.

## Predict first

```python
names = ["Atieno", "Ouma", "Njeri", "Kevin"]
print(names[1:2])
print(names[1])
print(names[-1:])
```

<details>
<summary>What it prints</summary>

```output
['Ouma']
Ouma
['Kevin']
```

An index gives you one thing. A slice always gives you a list, even when there's only one thing in it.

</details>

## Steps

1. `fix_me.py`: Njeri's `remove_zeros`. It must take **every** zero out of the list it's given. Here the list itself should change, so change what the loop walks through.
2. `pieces.py`, `last_ones(amounts, count)`: return the last `count` amounts, in the same order. If there are fewer, return them all. And what if `count` is 0?
3. `pieces.py`, `numbered(names)`: return a list of texts, like `["1. Atieno", "2. Ouma"]`.
4. `pieces.py`, `add_guest(name, guests)`: make the second parameter optional, so that a call without it starts with an empty list. Put `name` at the end of `guests` and return `guests`.
5. Check your work:

   ```bash
   python course.py test 20
   ```

## The kata: Tables of Four

For the yearly party, the members sit at small tables. In `kata.py`, `tables(names, size)` cuts the list into pieces of `size` names. The last table may have fewer.

`tables(["Atieno", "Ouma", "Njeri", "Kevin", "Halima"], 2)` returns `[["Atieno", "Ouma"], ["Njeri", "Kevin"], ["Halima"]]`.

Yes, a list can hold lists. And `range(0, 10, 4)` counts in steps of four: 0, 4, 8.

## When you're stuck

- **`last_ones(amounts, 0)` returns everything**: `-0` is `0`, so `[-0:]` means "from the start". Deal with 0 first.
- **I'm one short**: the stop isn't included. For index 1, 2 and 3, write `[1:4]`.
- **`TypeError: can only concatenate list (not "str") to list`**: you're adding a name to a slice with `+`. A slice is a list. Use an index, or `append`.
- **`numbered` starts at 0**: `enumerate` starts at 0 unless you say `start=1`.
- **`add_guest` remembers the guests of the last call**: the default is `[]`. Read "One more list surprise" again.

## Check yourself

1. `names` has 12 members. How many are in `names[3:7]`?
2. Why does `paid[:100]` work when `paid[100]` crashes?
3. You change a slice: `first = names[:3]`, then `first.append("Guest")`. Did `names` change?

<details>
<summary>Answers</summary>

1. Four: index 3, 4, 5 and 6. The stop minus the start gives the number.
2. A slice means "what there is between here and there". An index means "exactly this one", and it isn't there.
3. No. A slice is a new list.

</details>

## Sources

- [Python tutorial: lists and slices](https://docs.python.org/3/tutorial/introduction.html#lists)
- [Python documentation: `enumerate`](https://docs.python.org/3/library/functions.html#enumerate)
- [Python tutorial: `for` statements, and changing a list in the loop](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [Python FAQ: why are default values shared?](https://docs.python.org/3/faq/programming.html#why-are-default-values-shared-between-objects)
