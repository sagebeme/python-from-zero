# Day 49: Behave Like Python

## The brief

Your class `Money` works, but it's clumsy. To add two amounts you write `a.plus(b)`. To sort them you need a `key`. And when Njeri prints a list of them, the screen fills with `<money.Money object at 0x7f...>`.

Numbers and texts don't have that problem. `+`, `<`, `len` and `for` work with them. That's no privilege. Python asks each object how it wants to do these things, and your objects may answer too.

## What you'll use

When you write `a + b`, Python calls a method of `a` named `__add__`. There's one for almost everything. They're called **special methods**, or "dunder" methods, for their **d**ouble **under**scores. You've written one already: `__init__`.

| You write | Python calls | It should return |
|---|---|---|
| `repr(a)`, or `a` inside a printed list | `a.__repr__()` | text for programmers |
| `print(a)`, `str(a)`, `f"{a}"` | `a.__str__()` | text for people |
| `a == b` | `a.__eq__(b)` | `True` or `False` |
| `a < b`, `sorted`, `max`, `min` | `a.__lt__(b)` | `True` or `False` |
| `a + b` | `a.__add__(b)` | a new object |
| `len(a)` | `a.__len__()` | a whole number |
| `for x in a`, `x in a`, `sorted(a)` | `a.__iter__()` | an iterator |

You write the methods, and never call them by hand. Here's a bag of maize, weighed in kilos:

```python
class Bag:
    def __init__(self, kilos):
        self.kilos = kilos

    def __repr__(self):
        return f"Bag({self.kilos})"

    def __eq__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented
        return self.kilos == other.kilos

    def __add__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented
        return Bag(self.kilos + other.kilos)


print(Bag(50) + Bag(40))
print(Bag(50) == Bag(50), Bag(50) == "fifty")
print([Bag(50), Bag(40)])
```

```output
Bag(90)
True False
[Bag(50), Bag(40)]
```

**Two ways to show it.** `__repr__` is for you, when you look for a mistake. The best one looks like the code that makes the object. `__str__` is for everybody else. Without a `__str__`, `print` uses `__repr__`. If you write only one, write `__repr__`.

**`NotImplemented`** means: "I don't know how to do this with that thing". `isinstance(other, Bag)` asks whether `other` was made from the class `Bag`. If it wasn't, you hand back `NotImplemented`, and Python does the sensible thing: `==` gives `False`, and `+` and `<` raise a `TypeError`.

**`+` makes something new.** `2 + 3` doesn't change the 2. So `__add__` returns a new object, and leaves both others alone.

**Looping over your own object.** The simplest `__iter__` hands over the iterator of a list you already have: `return iter(self._names)`. An **iterator** is a thing that gives out the next item each time it's asked. More about that on Day 52. As a bonus, `in` and `sorted` work too.

## Predict first

```python
class Bag:
    def __init__(self, kilos):
        self.kilos = kilos

    def __str__(self):
        return f"{self.kilos} kg"

    def __repr__(self):
        return f"Bag({self.kilos})"


bag = Bag(50)
print(bag)
print([bag])
print(f"One bag: {bag}")
```

<details>
<summary>What it prints</summary>

```output
50 kg
[Bag(50)]
One bag: 50 kg
```

`print` and f-strings use `__str__`. A list shows what's in it with `__repr__`. That's why `print(["a"])` has quotes and `print("a")` hasn't.

</details>

## Steps

1. `money.py`: write `__repr__` and `__str__`. For people it's `KES 1,500`, with the comma from Day 4.
2. Write `__eq__` and `__lt__`. If `other` isn't `Money`, return `NotImplemented`. With `<` alone, `sorted` and `max` work already.
3. Write `__add__`. It returns a new `Money`. To add up a whole list, `sum` needs a start: `sum(amounts, Money(0))`.
4. `book.py`: `add` writes a name down, once. Then `__len__` and `__iter__`, and the book works with `len`, `for`, `in` and `sorted`.
5. Check your work:

   ```bash
   python course.py test 49
   ```

## The kata: The Longest Meeting

In `kata.py`, `Duration(65)` is 65 minutes. Make `str` show it as `1:05`, `+` add two of them, and `max` find the longest. Which special methods does that take? The minutes always have two digits: `f"{5:02}"` is `05`.

## When you're stuck

- **A `TypeError` that names `__str__` and `NoneType`**: the method prints instead of returning, or it's still empty.
- **`TypeError: unsupported operand type(s) for +: 'int' and 'Money'`** in `sum`: `sum` starts with 0, a plain number. Give it a start: `sum(amounts, Money(0))`.
- **`RecursionError` in `__eq__`**: you compared `self == other`, which calls `__eq__` again. Compare the shillings.
- **A `TypeError` about something that isn't an iterator**: `__iter__` returned the list itself. Wrap it: `iter(self._names)`.
- **`unhashable type: 'Money'`**: a class with its own `__eq__` can't go into a set or be a key in a dictionary any more, unless you also write `__hash__`. A frozen dataclass (Day 48) does both for you.

## Check yourself

1. You wrote only `__repr__`. What does `print(a)` show?
2. Why should `Money(50) + 500` be an error, when it could mean 550?
3. When should a class not have an `__add__`?

<details>
<summary>Answers</summary>

1. What `__repr__` returns. `print` falls back on it.
2. 500 what? It could be shillings, members or minutes. An error now is better than a wrong sum later. If you want it, write `Money(50) + Money(500)`.
3. When nobody would know what `+` means. What's Halima plus Kevin? Then a method with a clear name is better.

</details>

## Sources

- [Python documentation: special method names](https://docs.python.org/3/reference/datamodel.html#special-method-names)
- [Python tutorial: iterators](https://docs.python.org/3/tutorial/classes.html#iterators)
- [Python documentation: `total_ordering`](https://docs.python.org/3/library/functools.html#functools.total_ordering), for `<=` and `>=` as well
