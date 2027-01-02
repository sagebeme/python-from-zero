# Day 52: One at a Time

## The brief

Umoja's story has got around. A big savings society in Kisumu asks if your program could add up their payments too. They send a file: nineteen years, nine million lines. Your program reads all of it into a list, and the laptop stops answering.

But to add up, you never need all lines at once. You need one, then the next one. Mama Atieno doesn't lay nineteen years of pages on the table either. She turns them.

## What you'll use

### yield

A function with **`yield`** in it is a **generator**. `return` gives one answer and ends. `yield` gives one answer and **pauses**. Asked again, it goes on from there.

```python
def first_three():
    print("starting")
    yield 1
    print("going on")
    yield 2
    yield 3


numbers = first_three()
print("nothing has run yet")
print(next(numbers))
print(next(numbers))
```

```output
nothing has run yet
starting
1
going on
2
```

Calling the function doesn't run it. It gives you an **iterator**: a thing that hands out one item each time you ask. **`next`** asks. A `for` loop asks again and again until there's nothing left:

```python
def countdown(start):
    while start > 0:
        yield start
        start -= 1


for number in countdown(3):
    print(number)
print(sum(countdown(100)))
```

```output
3
2
1
5050
```

At no moment were there a hundred numbers in memory. Only one.

**It may never end.** `while True:` with a `yield` inside is fine, as long as whoever uses it stops asking. `islice` from `itertools` (Day 37) takes the first few:

```python
from itertools import islice


def even_numbers():
    number = 0
    while True:
        yield number
        number += 2


print(list(islice(even_numbers(), 5)))
```

```output
[0, 2, 4, 6, 8]
```

**A file does this already.** `for line in file:` (Day 29) reads one line at a time. `file.read()` and `list(file)` read everything.

**A generator in one line** looks like a list comprehension (Day 27) in round brackets. You've used it inside `sum(...)`: `sum(n * 2 for n in numbers)` makes no list.

**Only once.** A list can be read as often as you like. A generator hands out each item once, and then it's empty.

### The hints

Something you can loop over is an `Iterable`, and what a generator returns is an `Iterator`. In brackets stands what comes out: `Iterator[int]`. Both come from `collections.abc`.

### A limit makes you think

In the 1990s the PlayStation had 2 megabytes of memory. The levels of the game Crash Bandicoot were 8 to 16. So Andy Gavin, who programmed it with a small team, [wrote a system](https://all-things-andy-gavin.com/2011/02/04/making-crash-bandicoot-part-3/) that kept only part of a level in memory at a time. That's today's idea: hold what you need now, and let go of the rest.

Your laptop has thousands of times more memory, so nothing stops you from reading everything into a list. Nothing, until the file from Kisumu comes. So set the limit yourself, and measure. `tracemalloc` tells you the most memory Python used at one moment:

```python
import tracemalloc


def payments(count):
    for number in range(count):
        yield number % 1000


def peak_kb(job):
    tracemalloc.start()
    job()
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak // 1024


LIMIT_KB = 1000
print(peak_kb(lambda: sum(list(payments(1_000_000)))) < LIMIT_KB)
print(peak_kb(lambda: sum(payments(1_000_000))) < LIMIT_KB)
```

```output
False
True
```

Same sum, same million payments. With the list, the peak was about 31,000 KB on the laptop this was written on. With the generator, less than 1. Print the numbers and see yours.

**Is it always worth it?** No. Umoja's own file is small, and a list is easier to work with. Ask first how big it can get, and who has to wait or pay when it does. Then measure.

## Predict first

```python
def names():
    yield "Halima"
    yield "Kevin"


people = names()
print(list(people))
print(list(people))
```

<details>
<summary>What it prints</summary>

```output
['Halima', 'Kevin']
[]
```

The first `list` took everything. For the second there was nothing left, and Python doesn't complain. If you need the names twice, keep a list, or call `names()` again: that starts a new one.

</details>

## Steps

1. `stream.py`, `amounts(lines)`: each line looks like `Halima Yusuf;500`. Yield the amounts as numbers, and skip empty lines.
2. `running_total(numbers)`: after each number, yield the sum so far.
3. `in_groups(names, size)`: at the party, guests sit at tables of `size`. Collect names in a list, and yield it when it's full. Don't forget the guests at the last table, who may be fewer.
4. `total_in_file(path)`: open the file and add up its amounts. Give the open file itself to `amounts`. A test does this with a file of 100,000 lines, and measures the memory.
5. `fix_me.py`: it says there were 0 payments. Find out why, and mend it.
6. Check your work:

   ```bash
   python course.py test 52
   ```

## The kata: Every Meeting, for Ever

In `kata.py`, write `meeting_days(year, month)`. It yields the second Saturday of that month, then of the next month, and so on without end. The second Saturday is always between the 8th and the 14th. For a date, `weekday()` is 5 on a Saturday (Day 36). Mind December.

`list(islice(meeting_days(2026, 12), 2))` gives 12 December 2026 and 9 January 2027.

## When you're stuck

- **It prints `<generator object ...>`**: you printed the generator, not what comes out of it. Put `list(...)` around it, if it ends.
- **`StopIteration`**: you called `next` on an iterator that's empty.
- **The program hangs**: you called `list` or `sum` on a generator that never ends. Use `islice`.
- **The last group is missing**: the loop is over and the group isn't full, so nobody yielded it. Look after the loop whether something is left.
- **All my groups are the same, or empty**: you emptied the list with `clear()` after the `yield`, but the caller still has that very list (Day 19). Start a new one: `group = []`.

## Check yourself

1. What happens when you call a function that has a `yield` in it?
2. Why does `len(countdown(3))` raise a `TypeError`?
3. When is a list better than a generator?
4. You want to know how many payments there are, and stay under the limit. Why is `len(list(...))` a bad way, and what would you write?

<details>
<summary>Answers</summary>

1. Nothing in it runs yet. You get an iterator. The code starts with the first `next`, or when a loop asks for the first item.
2. A generator doesn't know how many items will come. It would have to run to the end to find out, and then they'd be gone.
3. When you need the items more than once, in another order, or need to know how many there are.

4. It builds the whole list only to count it, so it needs all that memory. `sum(1 for payment in payments(1_000_000))` counts them one at a time. Check both with `peak_kb`.
</details>

## Sources

- [Python tutorial: generators](https://docs.python.org/3/tutorial/classes.html#generators)
- [Python documentation: functional programming HOWTO, iterators](https://docs.python.org/3/howto/functional.html#iterators)
- [Ned Batchelder: loop like a native](https://nedbatchelder.com/text/iter.html)
- [Python documentation: `tracemalloc`](https://docs.python.org/3/library/tracemalloc.html)
- [Andy Gavin: Making Crash Bandicoot, part 3](https://all-things-andy-gavin.com/2011/02/04/making-crash-bandicoot-part-3/)
