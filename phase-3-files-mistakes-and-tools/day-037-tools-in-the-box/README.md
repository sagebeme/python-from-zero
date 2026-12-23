# Day 37: Tools in the Box

## The brief

Who was late most often this year? What's the usual payment? You could write loops for that, and since Day 22 you know how. But Python comes with a large box of tools that are already written and tested, the **standard library**. You've used `csv`, `json` and `datetime` from it.

Today you open a few more drawers. Knowing that a tool exists is half the work.

## What you'll use

### Counter: count things

A **`Counter`** is a dictionary that counts:

```python
from collections import Counter

late = ["Kevin", "Musa", "Kevin", "Zawadi", "Kevin", "Musa"]
times = Counter(late)
print(times["Kevin"])
print(times["Halima"])
print(times.most_common(2))
```

```output
3
0
[('Kevin', 3), ('Musa', 2)]
```

A name it has never seen counts as 0, without a `KeyError`. `most_common(2)` gives the two highest, as pairs (Day 21).

### defaultdict: a dictionary that fills itself

To group things, you need an empty list for every new name. On Day 23 you checked for that yourself. A **`defaultdict`** makes it for you:

```python
from collections import defaultdict

groups = defaultdict(list)
groups["Halima"].append(500)
groups["Halima"].append(700)
print(dict(groups))
```

```output
{'Halima': [500, 700]}
```

`defaultdict(list)` means: when a key isn't there, call `list()` and put the empty list in. You give it the function's name, without brackets after it. Take care: **looking** is enough to add a key. That's why we turn it into a normal dictionary with `dict()` before passing it on.

### itertools: ways to loop

**`accumulate`** keeps a running total, and **`combinations`** makes every group of a certain size:

```python
from itertools import accumulate, combinations

print(list(accumulate([500, 500, 200])))
print(list(combinations(["tea", "bread", "fruit"], 2)))
```

```output
[500, 1000, 1200]
[('tea', 'bread'), ('tea', 'fruit'), ('bread', 'fruit')]
```

These tools give their results one at a time, when asked. `list()` asks for all of them. (Day 52 shows how that works.)

### statistics: the usual one

```python
from statistics import mean, median

payments = [500, 500, 500, 500, 20000]
print(mean(payments))
print(median(payments))
```

```output
4400
500
```

- The **mean** is what most people call the average: the sum, divided by how many.
- The **median** is the one in the middle, when they're sorted.

One big payment pulls the mean up to 4,400, which nobody paid. The median says what's usual. When someone tells you an average, ask which one.

## Predict first

```python
from collections import Counter

box = Counter()
box["tea"] += 2
box["bread"] += 1
box.update(["tea", "fruit"])
print(box["tea"], box["fruit"], box["sugar"])
print(len(box))
```

<details>
<summary>What it prints</summary>

```output
3 1 0
3
```

`update` counts more things into the same counter. Asking a `Counter` for `sugar` gives 0 and doesn't add it, so there are three keys. (A `defaultdict` would have added it.)

</details>

## Steps

All in `summary.py`. Each one needs only a line or a few.

1. `most_often_late(names, how_many)`: the names that come up most, as pairs.
2. `group_payments(payments)`: a normal dictionary with a list of amounts for each name. `payments` is a list of pairs like `("Halima", 500)`.
3. `box_over_time(amounts)`: what's in the box after each payment.
4. `usual_payment(amounts)`: return two numbers, the mean rounded with `round()`, and the median.
5. Check your work:

   ```bash
   python course.py test 37
   ```

## The kata: Who Cooks Together?

Two people cook for each meeting. In `kata.py`, `cooking_pairs(names)` returns every possible pair, each one once: Halima with Kevin is the same as Kevin with Halima. With 12 members there are 66 pairs, so it takes five and a half years until everyone has cooked with everyone.

Try it first with two loops (Day 11). Then do it with one tool.

## When you're stuck

- **`<itertools.accumulate object at ...>`**: the tool is waiting to be asked. Put `list()` around it.
- **`TypeError: first argument must be callable or None`**: you wrote `defaultdict([])` or `defaultdict(list())`. Give it the function itself: `defaultdict(list)`.
- **`statistics.StatisticsError`**: there's no mean of an empty list. Check that there's something in it.
- **`cannot import name 'mean' from 'statistics'`**: is your own file called `statistics.py`? Python finds yours first (Day 35).

## Check yourself

1. What does `Counter("mississippi")` count?
2. Five members have 1,000, 1,000, 2,000, 3,000 and 93,000 saved. What are the mean and the median?
3. When is it better to write your own loop?

<details>
<summary>Answers</summary>

1. The letters. A text is looped over letter by letter, and the `i` and the `s` come 4 times each.
2. The mean is 20,000 and the median is 2,000. "The average member has 20,000" is true, and it misleads.
3. When the tool makes the line harder to read than the loop, or when you need to do several things at once.

</details>

## Sources

- [Python documentation: `collections`](https://docs.python.org/3/library/collections.html)
- [Python documentation: `itertools`](https://docs.python.org/3/library/itertools.html)
- [Python documentation: `statistics`](https://docs.python.org/3/library/statistics.html)
