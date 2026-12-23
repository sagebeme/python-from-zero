# Day 47: An Account That Can't Go Wrong

## The brief

Kevin's savings stand at minus 200 shillings. Nobody can save less than nothing, but there it is. You look for the place where it went wrong, and find nine: nine places in the program change `kevin.savings` directly, and eight of them check first.

Mama Atieno has a simpler system. Only she opens the cash box. Ask her, and she looks inside before she says yes. Today you build a class like her: the only way to the money leads past the check.

## What you'll use

**Rules that always hold.** An account has a rule: the balance is never below 0. Not only at the end of the day, but after every single action. If every method keeps the rule, then it always holds, and nobody else has to check.

That works only if nobody goes around the methods. Two tools help.

**A name that starts with `_`** says: "this is private. Use my methods instead." Python doesn't lock it. It's a sign on the door, and programmers respect it.

**`@property`** makes a method that's read like a value, without brackets. People can look, but not write:

```python
class CashBox:
    def __init__(self):
        self._coins = 0

    @property
    def coins(self):
        """How many coins are inside."""
        return self._coins

    def put_in(self, number):
        if number <= 0:
            raise ValueError("put in at least one coin")
        self._coins += number


box = CashBox()
box.put_in(3)
print(box.coins)
box.coins = 1000
```

```output
3
AttributeError: property 'coins' of 'CashBox' object has no setter
```

No setter means: there's no way to set it. (`@` puts something extra on the function under it, as on Day 44.)

**Check first, then change.** In `put_in`, the check comes before the `+=`. If something is refused, nothing has changed yet. Turn the two around, and a refused action leaves half its work behind.

**Don't store what you can work out.** If you keep both a balance and a list of payments, one day they'll disagree. Keep the list, and let `balance` add it up. Then they can't.

**Don't hand out your own list.** Whoever gets it can change it (Day 19). Hand out a `tuple`, which can't be changed (Day 21).

## Predict first

```python
class Box:
    def __init__(self):
        self._names = ["Halima"]

    @property
    def names(self):
        return self._names


box = Box()
box.names.append("A thief")
print(box.names)
```

<details>
<summary>What it prints</summary>

```output
['Halima', 'A thief']
```

You can't write `box.names = ...`, but you got the real list, and a list can be changed from inside. `return tuple(self._names)` closes this door.

</details>

## Steps

1. `account.py`: `balance` and `history` are read without brackets. Add what's missing above them, and write them. The balance is the sum of the history.
2. `deposit`: refuse 0 and less. Then write the amount into the history.
3. `withdraw`: refuse 0 and less with a `ValueError`, and more than there is with `NotEnoughMoney`. Taking out the very last shilling is allowed. In the history it's a negative number.
4. `transfer(source, target, amount)`: use the two methods you have. Think about the order. Which one can be refused? If it is, the other account mustn't have changed.
5. Check your work. One of the tests does a thousand random things to two accounts, and looks after each one if the rules still hold:

   ```bash
   python course.py test 47
   ```

## The kata: Seats in the Hall

For the anniversary party, Umoja rents a hall. In `kata.py`, write `Hall`. It has a number of seats, `book(number)` takes some, `cancel(number)` gives some back, and `free` can be read. There can never be more seats taken than there are, or fewer than none.

## When you're stuck

- **`TypeError: 'int' object is not callable`**: you wrote `self.balance()`. With `@property` it's read without brackets: `self.balance`.
- **`<bound method ...>` instead of a number**: the other way round. `@property` is missing above the method.
- **`RecursionError`**: `balance` returns `self.balance`, which asks itself again and again. Return the sum of `self._history`.
- **`AttributeError: property 'balance' of 'Account' object has no setter`** inside your own class: `self.balance -= amount` can't work, because nothing is stored there. Add to the history.
- **"a refused transfer has moved money"**: you put the money in before you took it out.

## Check yourself

1. Can somebody still write `account._history.append(-9000)`?
2. Why is `NotEnoughMoney` made from `ValueError`?
3. Why does `transfer` need no check of its own?

<details>
<summary>Answers</summary>

1. Yes. The underscore is a sign, not a lock. But nobody does it by accident any more, and it's easy to search for.
2. So the caller can choose: `except NotEnoughMoney` for this case only, or `except ValueError` for everything that's refused (Day 34).
3. `withdraw` checks everything and comes first. If it's refused, the error leaves `transfer` before `deposit` runs.

</details>

## Sources

- [Python documentation: `property`](https://docs.python.org/3/library/functions.html#property)
- [Python tutorial: private variables](https://docs.python.org/3/tutorial/classes.html#private-variables)
