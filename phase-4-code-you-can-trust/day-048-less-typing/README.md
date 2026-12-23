# Day 48: Less Typing

## The brief

You want a class for a payment: the M-Pesa code, the name, the amount, a note. So you write `self.code = code`, `self.name = name`, `self.amount = amount`, `self.note = note`. Every name three times. Then you compare two equal payments, and Python says they're different. You print one, and get `<__main__.Payment object at 0x...>`.

For classes that mostly hold data, Python can write all of that itself. You say which fields there are, and that's it.

## What you'll use

A **dataclass** is a class where you only list the fields:

```python
from dataclasses import dataclass


@dataclass
class Guest:
    name: str
    table: int
    vegetarian: bool = False


halima = Guest("Halima", 1)
print(halima)
print(halima.table)
print(halima == Guest("Halima", 1))
```

```output
Guest(name='Halima', table=1, vegetarian=False)
1
True
```

`@dataclass` reads the list and writes three methods for you: `__init__`, one that shows the object, and one that compares all fields.

- **`name: str`** says: there's a field `name`, and it's meant to hold text. The part after the colon is a **type hint**. Python doesn't check it. Day 51 is about that.
- **`= False`** is a default value (Day 16). Fields with one come last.
- You can add your own methods below, as in any class.

**A list as default needs care.** `payments: list = []` would be one list for all objects, the mistake with the tables on Day 46. A dataclass refuses it with a `ValueError`. Tell it instead how to make a new one each time:

```python
from dataclasses import dataclass, field


@dataclass
class Table:
    number: int
    guests: list = field(default_factory=list)


first = Table(1)
second = Table(2)
first.guests.append("Halima")
print(first)
print(second)
```

```output
Table(number=1, guests=['Halima'])
Table(number=2, guests=[])
```

**Frozen.** Some things shouldn't change after they happened. With `@dataclass(frozen=True)`, setting a field raises an error. If you need another version, `replace` makes a new object and leaves the old one alone:

```python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Ticket:
    number: int
    seat: str


old = Ticket(7, "A1")
new = replace(old, seat="B4")
print(old)
print(new)
old.seat = "C9"
```

```output
Ticket(number=7, seat='A1')
Ticket(number=7, seat='B4')
dataclasses.FrozenInstanceError: cannot assign to field 'seat'
```

**Checking at the door.** `__init__` is written for you, so where do you check? In a method called `__post_init__`. It runs right after ("post" means after), when the fields are filled.

## Predict first

```python
from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


class Plain:
    def __init__(self, x, y):
        self.x = x
        self.y = y


print(Point(1, 2) == Point(1, 2))
print(Plain(1, 2) == Plain(1, 2))
```

<details>
<summary>What it prints</summary>

```output
True
False
```

The dataclass compares the fields. An ordinary class compares whether it's one and the same object, like `is` (Day 19). These are two objects, so it says `False`.

</details>

## Steps

1. `payments.py`, `Payment`: make it a frozen dataclass with four fields: `code`, `name`, `amount`, and `note`, which is empty text by default.
2. Add `__post_init__` to it. An amount of 0 or less raises a `ValueError`.
3. `Member`: a dataclass that isn't frozen, because members keep paying. Its fields are `name`, `phone` and `payments`, a new empty list for each member. Then write `total`.
4. `without_repeats(payments)`: Safaricom sometimes sends the same message twice. Return a new list with each payment once. `in` uses `==`, and `==` works now.
5. `corrected(payment, amount)`: Njeri typed 50 instead of 500. Return a new payment with the right amount.
6. Check your work:

   ```bash
   python course.py test 48
   ```

## The kata: The Shopping List

The party needs rice and a cake. In `kata.py`, make `Item` a dataclass with `name`, `price` and `count` (1 by default). `cost()` returns what the line costs, and `bill(items)` what the whole list costs.

## When you're stuck

- **`takes no arguments`**: the `@dataclass` line is missing above the class, so nobody wrote an `__init__`.
- **`ValueError: mutable default`** and then more: you gave a field `= []`. Use `field(default_factory=list)`.
- **`TypeError: non-default argument`** and then more: a field without a default stands below one that has one. Move it up.
- **`AttributeError` about a field you listed**: you wrote `code = str` with an equals sign. It's a colon: `code: str`.
- **`FrozenInstanceError` in `corrected`**: you tried to change the payment. `replace(payment, amount=amount)` makes a new one.

## Check yourself

1. `amount: int`, and somebody writes `Payment("A1", "Halima", "500")`. Does the hint stop them?
2. Why is a payment frozen, but a member isn't?
3. When would you write an ordinary class instead?

<details>
<summary>Answers</summary>

1. No. A hint is a note, not a check. Here, `"500" <= 0` in your `__post_init__` happens to crash with a `TypeError`, but that's luck.
2. A payment happened once, and what's written about it shouldn't change behind your back. A member's list of payments grows every month.
3. When it's about what the object does and which rules it keeps, more than about its fields. The account from Day 47 hides its history. A dataclass would show it to everybody.

</details>

## Sources

- [Python documentation: `dataclasses`](https://docs.python.org/3/library/dataclasses.html)
- [Python documentation: mutable default values](https://docs.python.org/3/library/dataclasses.html#mutable-default-values)
- [Python documentation: post-init processing](https://docs.python.org/3/library/dataclasses.html#post-init-processing)
