# Day 50: Built from Parts

## The brief

Kevin wants to buy a motorbike, and he knows himself. "Give me an account that won't let me take anything out until I've saved 3,000 for the deposit." It's an account like all the others, with one difference.

You could copy the class and change three lines. Then every mistake you mend in one has to be mended in the other too, and one day you'll forget. Today you build new classes from the ones you have. There are two ways, and it matters which one you pick.

## What you'll use

### A is a B: inheritance

```python
class Guest:
    def __init__(self, name):
        self.name = name

    def badge(self):
        return f"Karibu, {self.name}"


class Speaker(Guest):
    def __init__(self, name, topic):
        super().__init__(name)
        self.topic = topic

    def badge(self):
        return f"{super().badge()} (speaks about {self.topic})"


print(Guest("Musa").badge())
print(Speaker("Halima", "sewing").badge())
```

```output
Karibu, Musa
Karibu, Halima (speaks about sewing)
```

`class Speaker(Guest)` means: a speaker **is a** guest. It gets everything a guest has. That's called **inheritance**. `Guest` is the **parent class**, and `Speaker` the **child class**.

- A method with a new name is added.
- A method with the same name replaces the parent's. That's called **overriding**.
- **`super()`** reaches the parent's version. So you don't have to copy it: call it, and do your bit before or after.

If the child has its own `__init__`, call `super().__init__(...)` first. Otherwise the parent's attributes are never set.

### A has a B: composition

```python
class Kitchen:
    def __init__(self):
        self.plates = 40


class Party:
    def __init__(self):
        self.kitchen = Kitchen()


print(Party().kitchen.plates)
```

```output
40
```

A party isn't a kitchen. It **has** one. So the kitchen is an attribute. This is called **composition**: putting something together from parts.

### Which one?

Say the sentence aloud. "A speaker is a guest." True, and wherever a guest is welcome, a speaker is too. "A party is a kitchen." Nonsense.

When in doubt, take composition. With inheritance you get **everything** the parent can do, also what you never wanted. With a part, you decide what shows on the outside.

## Predict first

```python
class Animal:
    def speak(self):
        return "..."

    def twice(self):
        return self.speak() + self.speak()


class Goat(Animal):
    def speak(self):
        return "Meh"


print(Animal().twice())
print(Goat().twice())
```

<details>
<summary>What it prints</summary>

```output
......
MehMeh
```

`twice` is written in `Animal`, but `self` is a goat. For `self.speak()`, Python looks in `Goat` first, finds it, and uses that. The parent calls the child's method without knowing that children exist.

</details>

## Steps

1. Read `Account` in `accounts.py`. It's finished.
2. `GoalAccount`, `__init__`: let the parent do its part with `super()`, then remember the goal.
3. `GoalAccount.withdraw`: refuse with a `ValueError` until the goal was reached. After that, let the parent's `withdraw` do the work, with its checks. Once Kevin has had 3,000, the money stays free, even when the balance goes down again. So something has to remember that he got there. Which other method could notice it?
4. `GoalAccount.describe`: take the parent's line, and add the goal.
5. `Treasury`: it has two accounts. `receive(600)` puts 100 into welfare and the rest into savings.
6. Check your work:

   ```bash
   python course.py test 50
   ```

## The kata: Not a List

In `kata.py`, `Rota` works, but it was built as a child of `list`. So it can do everything a list can, and yesterday someone called `rota.clear()`. Rebuild it: a rota **has** a list. From outside, only `next_cook` and `swap` work.

## When you're stuck

- **`AttributeError: 'GoalAccount' object has no attribute '_balance'`**: your `__init__` doesn't call `super().__init__(owner)`.
- **`RecursionError`** in `withdraw`: you wrote `self.withdraw(amount)` inside `withdraw`. The parent's version is `super().withdraw(amount)`.
- **After the first withdrawal, the next one is refused**: you compare the balance with the goal in `withdraw`. The balance has gone down. Remember in `deposit` that the goal was reached.
- **`missing 1 required positional argument: 'owner'`**: an `Account` needs an owner: `Account("Umoja savings")`.
- **`'Rota' object has no attribute 'index'`**: it isn't a list any more. Ask the list inside: `self._names.index(a)`.

## Check yourself

1. Is a treasury an account?
2. `GoalAccount` has no method `balance` of its own. Why does `kevin.balance` work?
3. A `GoalAccount` refuses withdrawals that an `Account` would allow. Can that be a problem?

<details>
<summary>Answers</summary>

1. No, it has two. If it were one, you could call `treasury.withdraw(5000)`, and nobody would know from which pot.
2. Python looks in `GoalAccount`, finds nothing, and looks in the parent.
3. Yes. Code that works with any `Account` may be surprised. Here both raise a `ValueError`, so a caller who expects that is fine. The less a child surprises, the better.

</details>

## Sources

- [Python tutorial: inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [Python documentation: `super`](https://docs.python.org/3/library/functions.html#super)
- [Brandon Rhodes: composition over inheritance](https://python-patterns.guide/gang-of-four/composition-over-inheritance/)
