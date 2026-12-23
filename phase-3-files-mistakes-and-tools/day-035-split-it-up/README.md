# Day 35: Split It Up

## The brief

Your program for the chama is one long file now. To change how money is written, you scroll past phone numbers, and to use `kes` in a new program, you copy it. Last week you mended a mistake in one copy and forgot the other.

Good kitchens have a drawer for spoons and a drawer for knives. Today your program gets drawers.

## What you'll use

A **module** is a Python file that other files can use. You've used modules that come with Python: `random`, `csv`, `json`. Your own files work the same way. You **import** them, without the `.py`.

A folder with modules in it is a **package**. Today's looks like this:

```text
starter/
    main.py            the program you run
    umoja/
        __init__.py    says: this folder is a package
        money.py       kes, share
        people.py      PHONES, first_name, phone_of
```

There are two ways to import. Both of these run in the finished version of today's folder:

```python
import umoja.money
from umoja.people import first_name

print(umoja.money.kes(1500))
print(first_name("Halima Yusuf"))
```

```output
KES 1,500
Halima
```

- `import umoja.money` brings in the module. You write its name each time, so everyone sees where `kes` comes from.
- `from umoja.people import first_name` brings in one name. It's shorter.
- `import umoja.money as money` gives the module a shorter name.

Avoid `from umoja.money import *`, which brings in everything. Nobody can tell later which name came from where.

### Importing runs the file

At the first `import`, Python reads the module **from top to bottom**, as if you ran it. A `def` only makes a function, so that's harmless. But a `print` or an `input()` at the top level would happen too, in the middle of somebody else's program.

Every file knows how it was started. In the file you run, the name **`__name__`** (two underscores on each side) holds the text `"__main__"`. In an imported file, it holds the module's own name:

```python
import umoja.money

print(umoja.money.__name__)
print(__name__)
```

```output
umoja.money
__main__
```

So this says "only when I'm the file being run":

```python
def main():
    print("Sharing the box...")


if __name__ == "__main__":
    main()
```

```output
Sharing the box...
```

You'll see these two lines at the end of nearly every Python program. `main` isn't a special word. It's a habit, and a good one: the file can be run, and its functions can also be borrowed.

**What goes where?** Things that change together live together. If you can't describe a module without the word "and", it's perhaps two.

## Predict first

There's a file `tea.py`:

```text
print("boiling water")

def cups(people):
    return people * 2
```

And another file runs these lines:

```text
import tea
import tea
print(tea.cups(3))
```

<details>
<summary>What it prints</summary>

```text
boiling water
6
```

Importing runs the file, so `boiling water` appears although nobody asked for it. It appears once: at the second `import`, Python remembers that it has the module already.

</details>

## Steps

1. Run `big.py` and look at what it prints. Your new program should print the same.

   ```bash
   python course.py run 35 big.py
   ```

2. `umoja/money.py`: copy `kes` and `share` into it.
3. `umoja/people.py`: copy `PHONES`, `first_name` and `phone_of`.
4. `main.py`: import what you need, and write `main()` with the last lines of `big.py`. Call it under `if __name__ == "__main__":`.
5. Check your work:

   ```bash
   python course.py run 35 main.py
   python course.py test 35
   ```

This is called **refactoring**: changing how a program is built, but not what it does.

## The kata: Run or Borrowed?

In `kata.py`, `countdown(start)` returns a list, so that `countdown(3)` gives `[3, 2, 1]`. When the file is run, it prints 3, 2, 1 and `The meeting starts!`, each on its own line. When it's imported, it prints nothing.

## When you're stuck

- **`ModuleNotFoundError: No module named 'umoja'`**: Python looks in the folder of the file you run. Is `umoja` next to `main.py`? Never write `.py` in an import.
- **`ImportError: cannot import name 'kes' from 'umoja.money'`**: `kes` isn't in that file, or you haven't saved it.
- **`module 'random' has no attribute 'choice'`**: your own file is called `random.py`, and Python finds yours before its own. Don't name files after modules you use.
- **`cannot import name ... (most likely due to a circular import)`**: two modules import each other. Move what both need into a third.
- **`main.py` prints nothing**: is there a call of `main()` at the end? A `def` alone runs nothing.

## Check yourself

1. Why is it bad to have `input()` at the top level of a module?
2. What's `__name__` in a file that you run?
3. You mend `kes` in `money.py`. How many other files must change?

<details>
<summary>Answers</summary>

1. Every program that imports the module would stop and ask the question.
2. The text `"__main__"`.
3. None. They all use the same one. That's the reason for today.

</details>

## Sources

- [Python tutorial: modules](https://docs.python.org/3/tutorial/modules.html)
- [Python documentation: `__main__`](https://docs.python.org/3/library/__main__.html)
