# Day 14: Write It Once

## The brief

Every member gets a small receipt when they pay: four lines, the same for everybody except the name and the amount. Your first version had those four lines twelve times, once for each member. Then Mama Atieno wanted `Asante!` at the end. You changed it in twelve places and missed one. It was Halima's, and she noticed.

Today you write the receipt once, give it a name, and use it as often as you like. This is the biggest step since Day 1.

## What you'll use

A **function** is a piece of program with a name. You've been using other people's all along: `print`, `len`, `input`. Now you make your own:

```python
def welcome():
    print("Karibu Umoja!")
    print("Take a seat.")


welcome()
welcome()
```

```output
Karibu Umoja!
Take a seat.
Karibu Umoja!
Take a seat.
```

There are two separate moments here:

1. **`def`** (short for *define*) teaches Python the new word `welcome`. The lines that belong to it are indented, as with `if` (Day 7). They are remembered, but **not run yet**.
2. **`welcome()`** is a **call**. Now the lines run. The brackets are what makes it happen.

### Leaving a gap to fill in

A receipt needs a name in it, and that name is different each time. So leave a gap:

```python
def greet(name):
    print(f"Karibu, {name}.")


greet("Halima")
greet("Kevin")
```

```output
Karibu, Halima.
Karibu, Kevin.
```

`name` in the first line is a **parameter**: a variable that gets its value when somebody calls the function. `"Halima"` is the **argument**: the value handed over. In the first call `name` is `"Halima"`, in the second it's `"Kevin"`.

With two parameters, the order decides which value goes where:

```python
def paid(name, amount):
    print(f"{name} paid KES {amount:,}")


paid("Halima", 1500)
```

```output
Halima paid KES 1,500
```

The `:,` inside the curly brackets puts a comma between the thousands. Mama Atieno likes that.

### Say what it does

The first thing inside a function can be a text in three double quotes. It's called a **docstring**. It tells people what the function does, so they can use it without reading every line:

```python
def paid(name, amount):
    """Print one line that says who paid how much."""
    print(f"{name} paid KES {amount:,}")
```

Your files already have docstrings, and they tell you what to write. Leave them where they are, and put your lines under them.

### How the tests use your file

From today, most tests don't look at what your program prints when you run it. They **open your file, and then call your functions themselves**, with their own names and amounts.

When Python opens a file, it runs it from the top to the bottom. So calls you wrote to try things out will run too. Put them **at the very bottom**, below all your functions, or remove them when you're done. At the bottom, every function already exists, and the tests ignore what those lines print. Only don't leave an `input()` there: nobody is sitting at the keyboard during a test, so it would crash.

## Predict first

```python
def closing():
    print("See you next month.")


print("Asante!")
closing()
print("Safe journey.")
```

<details>
<summary>What it prints</summary>

```output
Asante!
See you next month.
Safe journey.
```

`See you next month.` stands first in the file, but it isn't printed first. `def` only remembers it. It runs when Python reaches `closing()`, and afterwards Python carries on with the next line.

</details>

## Steps

1. `receipt.py`: write a whole function `welcome()` yourself, `def` line included. It prints `Karibu Umoja!` and then `The meeting starts at 2 pm.`
2. `receipt.py`, `receipt(name, amount)`: the `def` line is there, you write what's inside. `receipt("Halima", 1500)` prints:

   ```text
   RECEIPT
   Name: Halima
   Paid: KES 1,500
   Asante!
   ```

   Try it with two calls at the bottom of the file, and run it: `python course.py run 14 receipt.py`
3. `fix_me.py`: two mistakes. It should print `Karibu!`, `Tea is ready.` and `Asante!`, in that order.
4. Check your work:

   ```bash
   python course.py test 14
   ```

## The kata: In a Frame

In `kata.py`, write what's inside `box(text)`. It prints the text in a frame that always fits. `box("KARIBU")` prints:

```text
+--------+
| KARIBU |
+--------+
```

There's one space on each side of the text. `"-" * 5` gives five dashes, and `len(text)` tells you how long the text is.

## When you're stuck

- **Nothing is printed when I run my file**: you defined the function but never called it. Add a call at the bottom.
- **`NameError: name 'closing' is not defined`**: the call stands above the `def`. Python hasn't read that far yet. Move the call down.
- **`TypeError: receipt() missing 1 required positional argument: 'amount'`**: the function has two gaps and you filled one.
- **`IndentationError: expected an indented block`**: the line after `def` must start with four spaces.
- **Nothing happens, and there's no error either**: you wrote `closing` without brackets. That only mentions the function. `closing()` calls it.

## Check yourself

1. A file has one `def` with three `print` lines in it, and nothing else. What do you see when you run it?
2. In `def greet(name):` and `greet("Kevin")`, which is the parameter and which is the argument?
3. What would `paid(1500, "Halima")` print, if there were no `:,` in the function?

<details>
<summary>Answers</summary>

1. Nothing. The function is remembered but never called.
2. `name` is the parameter, the gap. `"Kevin"` is the argument, what goes in it.
3. `1500 paid KES Halima`. Python fills the gaps in order. It doesn't know what a name or an amount is.

</details>

## Sources

- [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python tutorial: documentation strings](https://docs.python.org/3/tutorial/controlflow.html#documentation-strings)
- [Python glossary: parameter](https://docs.python.org/3/glossary.html#term-parameter)
