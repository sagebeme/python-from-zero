# Day 53: Wrap It

## The brief

"Who called that function, and when?" You want to know it for all eight functions that touch the money. You could write the same line at the top of each. Then Mzee Ouma asks for the time as well, and you change eight functions again.

For ten days you've put `@` lines above functions, and each time something extra happened. Today you find out how, and make your own. It starts with something you've already used without thinking about it: a function is a value.

## What you'll use

### A function is a value

`greet()` with brackets calls the function. `greet` without brackets **is** the function. You can give it a second name, put it in a dictionary, or pass it to another function:

```python
def quietly(text):
    return text.lower()


def loudly(text):
    return text.upper()


def say(text, how):
    return how(text)


print(say("Karibu", loudly))
print(say("Karibu", quietly))
```

```output
KARIBU
karibu
```

You did this on Day 26: `sorted(names, key=len)`.

### A decorator

A function can also make a new function inside itself, and return it. If the new one calls the old one and does a bit more, it's a **wrapper**, like paper around a present:

```python
from functools import wraps


def polite(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Please wait.")
        return function(*args, **kwargs)

    return wrapper


@polite
def add(a, b):
    return a + b


print(add(500, 100))
```

```output
Please wait.
600
```

- **`@polite`** above `def add` is short for `add = polite(add)`. From then on, the name `add` stands for the wrapper. That's all the `@` does. A function used this way is a **decorator**.
- **`*args, **kwargs`** catches all arguments, whatever they are: `args` the ones without a name, `kwargs` the named ones. `function(*args, **kwargs)` hands them on. So the wrapper fits every function.
- **`return function(...)`**: without this `return`, the result would be lost.
- **`@wraps(function)`** copies the name and the docstring to the wrapper. Otherwise every decorated function would be called `wrapper` in error messages.

### Your own `with`

On Day 29, `with open(...)` closed the file for you, even after a crash. You can write such a helper with **`contextmanager`**. It's a generator (Day 52) with exactly one `yield`:

```python
from contextlib import contextmanager


@contextmanager
def cash_box():
    print("unlock")
    try:
        yield
    finally:
        print("lock")


with cash_box():
    print("count the money")
```

```output
unlock
count the money
lock
```

What's before the `yield` happens first. At the `yield`, your `with` block runs. Then it goes on. If the block crashes, the error comes out **at the `yield`**, so a `try` around it can catch it. `finally` (Day 33) runs in both cases. With `except`, you do something only after an error, and then `raise` sends it on.

### The hints

`Callable[[int], str]` is a function that takes an `int` and returns text. `Callable[..., Any]` is a function with any arguments and any result. `Any` switches the checking off, so use it only where you really can't know, as here.

## Predict first

```python
def loud(function):
    print("wrapping")

    def wrapper():
        print("before")
        function()

    return wrapper


@loud
def greet():
    print("Karibu")


print("ready")
greet()
```

<details>
<summary>What it prints</summary>

```output
wrapping
ready
before
Karibu
```

The decorator itself runs once, at the `@` line, when Python reads the function. The wrapper runs each time you call `greet`.

</details>

## Steps

1. `tools.py`, `total(members, value)`: `value` is a function. Call it with each member, and add up what it returns.
2. `logged`: a decorator that writes the function's name in the list `DIARY` before each call. The name is in `function.__name__`. The arguments and the result pass through unchanged.
3. `all_or_nothing(book)`: Halima sends Kevin money. It's taken from her, and then the program crashes. With this helper, the book goes back to how it was. Make a copy before the `yield`. After an error, put the old content back into the **same** dictionary with `clear` and `update`, and send the error on. Add what's missing above the `def`.
4. Check your work:

   ```bash
   python course.py test 53
   ```

## The kata: Remember the Answer

In `kata.py`, write the decorator `remember`. The first time somebody asks for a number, it calls the slow function and keeps the answer in a dictionary. The next time it looks there. Python has one ready, `functools.cache`, but today you make it yourself.

## When you're stuck

- **`TypeError: 'NoneType' object is not callable`**: your decorator doesn't return the wrapper. The last line is `return wrapper`, without brackets.
- **The decorated function returns `None`**: the wrapper calls the function, but doesn't return the result.
- **It runs at once, before anybody calls it**: you wrote `return wrapper()`. The brackets call it.
- **An error about a `generator` object in the `with` line**: `@contextmanager` is missing above the function.
- **The book isn't restored**: `book = before` only moves the name inside your function (Day 19). Change the dictionary itself: `book.clear()`, then `book.update(before)`.
- **`all_or_nothing` hides the error**: you caught it and didn't `raise` it again.

## Check yourself

1. What's the difference between `key=len` and `key=len()`?
2. Write `@logged` above `def pay` without using an `@`.
3. In `cash_box`, what happens if the `with` block crashes and there's no `try`?

<details>
<summary>Answers</summary>

1. `len` is the function itself, for `sorted` to call. `len()` calls it right now, without an argument, and crashes.
2. `pay = logged(pay)`, on a line after the function.
3. The error comes out at the `yield` and leaves the function there. "lock" is never printed, and the box stays open.

</details>

## Sources

- [Python glossary: decorator](https://docs.python.org/3/glossary.html#term-decorator)
- [Python documentation: `functools.wraps`](https://docs.python.org/3/library/functools.html#functools.wraps)
- [Python documentation: `contextlib.contextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager)
