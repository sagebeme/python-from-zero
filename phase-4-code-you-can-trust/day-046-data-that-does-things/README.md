# Day 46: Data That Does Things

## The brief

The members' book from Day 28 is a list of dictionaries, and around it lie eight functions: one adds a payment, one adds up, one cleans a phone number. To pay, you have to remember which function wants the whole book, and which one wants a single member. Last week Njeri gave one the other's data, and it took an hour to find.

What if a member knew by itself how to be paid? The data and the functions that belong to it, in one place. That's a class.

## What you'll use

A **class** is a plan for a kind of thing. An **object** is one thing made from the plan. One plan for a house, many houses.

```python
class Chair:
    def __init__(self, colour):
        self.colour = colour
        self.guests = 0

    def sit_down(self):
        self.guests += 1


first = Chair("blue")
second = Chair("red")
first.sit_down()
print(first.colour, first.guests)
print(second.colour, second.guests)
```

```output
blue 1
red 0
```

Piece by piece:

- **`class Chair:`** starts the plan. Names of classes start with a capital letter, by custom.
- **`Chair("blue")`** makes a new object. Python then runs `__init__` for you. The name has two underscores on each side, and is short for "initialise": set up at the start.
- **`self`** is the object itself. In `first.sit_down()`, `self` is `first`. In `second.sit_down()`, it would be `second`. You write `self` in the `def`, but not in the call: Python fills it in.
- **`self.colour = colour`** stores the value on the object. Such a value is an **attribute**. Without `self.` it would be a local name, gone at the end of the function (Day 17).
- **`sit_down`** is a function inside the class. That's called a **method**.

You've used objects and methods all along. `"halima".upper()` calls the method `upper` of a text. `names.append("Kevin")` calls one of a list. Now you make your own kinds.

**Each object has its own attributes.** One chair is taken, and the other still has 0.

**When is a class worth it?** When some values belong together, and several functions work on exactly those. For one function, a function is enough.

## Predict first

```python
class Jar:
    def __init__(self):
        self.shillings = 0

    def add(self, amount):
        self.shillings += amount


red = Jar()
green = Jar()
blue = red
red.add(50)
blue.add(20)
print(red.shillings, green.shillings, blue.shillings)
```

<details>
<summary>What it prints</summary>

```output
70 0 70
```

`Jar()` was called twice, so there are two jars. `blue = red` doesn't make a third. It's a second name for the red one, as with lists on Day 19. So both `add` calls went into the same jar.

</details>

## Steps

1. `member.py`: write `__init__`. It stores the name and the phone number, and starts with an empty list of payments.
2. Then `pay`, `total` and `first_name`. `pay` refuses 0 and less with a `ValueError` (Day 34), before it changes anything.
3. `fund.py`: the welfare fund. `collect(12)` adds 100 shillings for each of 12 members. `help(name)` gives 5,000, but only if there's enough.
4. `fix_me.py`: two tables, and somehow all guests sit at both. Run it, look where `guests` is made, and mend it. The section below tells you more if you're stuck.
5. Check your work:

   ```bash
   python course.py test 46
   ```

## The kata: The Food Queue

In `kata.py`, write the class `FoodQueue`. `join(name)` puts somebody at the end, `serve()` takes out the first and returns the name, and `waiting()` says how many are left. When nobody is waiting, `serve()` returns `None`. You choose the attribute it needs.

## When you're stuck

- **`takes 1 positional argument but 2 were given`**: `self` is missing in the `def`. Python always hands over the object first.
- **`AttributeError: 'Member' object has no attribute 'payments'`**: `__init__` doesn't set it, or its name is misspelled. It needs two underscores on each side.
- **`NameError: name 'payments' is not defined`**: inside a method, you have to write `self.payments`.
- **All tables share their guests**: a line like `guests = []` directly under `class` belongs to the plan, so there's one list for all. Make it in `__init__`, with `self.guests = []`, and each object gets its own.
- **It prints something like `<__main__.Member object at ...>`**: that's how Python shows an object that hasn't said how it wants to be shown. Print `halima.name` instead. On Day 49 you'll teach it better.

## Check yourself

1. What's the difference between `Member` and `Member("Halima Yusuf", "0700000105")`?
2. In `halima.pay(500)`, what are `self` and `amount`?
3. Where should a list go that every object needs for itself?

<details>
<summary>Answers</summary>

1. `Member` is the class, the plan. With the brackets you make one object from it.
2. `self` is `halima`, and `amount` is 500.
3. In `__init__`, as `self.something = []`.

</details>

## Sources

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html#class-objects)
- [Python tutorial: class and instance variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables)
