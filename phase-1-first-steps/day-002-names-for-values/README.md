# Day 2: Names for Values

## The brief

Yesterday's program always says the same thing. Mama Atieno's paper book is different: she writes a number, uses it again further down, and changes it when somebody pays. "Does your computer have a page for that?" she asks.

It does. Today you give names to numbers and texts, so that your program can remember them, use them and change them.

## What you'll use

### A place to try things

Open the terminal and type `python`. (On a Mac or Linux, type `python3` if `python` isn't found.) You'll see some text and then `>>>`. This is the **interactive prompt**: Python waits for one line, does it, shows the answer, and waits again. You don't type the `>>>`. It's there already.

```pycon
>>> 12 * 500
6000
>>> 6000 + 50
6050
>>> 6050 - 200
5850
```

`+` adds, `-` takes away and `*` multiplies. To leave, type `exit()` and press `Enter`. Nothing you type here is saved. It's for trying things. Programs that you want to keep go in a file.

### Giving a value a name

A **value** is a piece of information, like the number `500` or the text `"Halima"`. You can give it a name:

```python
members = 12
print(members)
```

```output
12
```

`members` is a **variable**: a name for a value. The `=` means "**let this name stand for that value**". It doesn't mean "is equal to", as in school. Python works out the right side first, and then puts the name on the left on the result.

```python
members = 12
contribution = 500
expected = members * contribution
print("We expect:", expected)
```

```output
We expect: 6000
```

Two things to see here:

- `expected` has no quotes in `print`, so Python shows its value. `"We expect:"` has quotes, so it's shown as it is.
- With a comma, `print` shows two things, with a space between them.

A name can have letters, numbers and `_`, but no spaces, and it can't start with a number. Choose names that say what they hold: `late_fine` is better than `x`.

### Changing it

```python
box = 500
box = box + 500
box = box + 50
print(box)
```

```output
1050
```

In school, `box = box + 500` is impossible. In Python it's an instruction: take what `box` holds now, add 500, and call the result `box` from now on.

### Tracing: be the computer

To **trace** a program is to go through it line by line, on paper, and write down what each name holds after each line. Here's the trace of the program above:

| Line | What it says | `box` after it |
|---|---|---|
| 1 | `box = 500` | 500 |
| 2 | `box = box + 500` | 1000 |
| 3 | `box = box + 50` | 1050 |
| 4 | `print(box)` | 1050, and it's shown on the screen |

This is the most useful habit in the whole course. When a program does something strange, make this table. The line where the table and your expectation differ is the line with the mistake.

## Predict first

Make a table with a column for `fine` and a column for `total`. Then guess what's shown.

```python
fine = 50
total = 500 + fine
fine = 100
print(total)
```

<details>
<summary>What it prints</summary>

```output
550
```

| Line | `fine` | `total` |
|---|---|---|
| 1 | 50 | (not there yet) |
| 2 | 50 | 550 |
| 3 | 100 | 550 |
| 4 | 100 | 550 |

Line 2 worked out `500 + 50` and kept the **answer**, 550. It doesn't remember where the 550 came from. Changing `fine` later changes only `fine`.

</details>

## Steps

1. At the interactive prompt, type `members = 12`, then `members * 500`, then `members = 10`, then `members * 500` again. Leave with `exit()`.
2. `tracing.py`: there's a small program at the top, written as comments. Make its table on paper, and then write your four answers in the file. Don't run anything until you've filled in the table.
3. `meeting.py`: two names are there already. Add a third one, `expected`, that multiplies them. Then print these lines, using the names and not the numbers:

   ```text
   Umoja Savings Group
   Members: 12
   We expect: 6000
   ```

   Now change `members` to 10 and run it again. Both lines should change by themselves. That's what names are for.
4. `fix_me.py`: Kevin's fine doesn't go into the box. Trace it, find out why, and mend one line.
5. Check your work:

   ```bash
   python course.py run 2 meeting.py
   python course.py test 2
   ```

## The kata: Change Places

Halima cooks in January and Kevin in February. They want to change places. In `kata.py`, `january` and `february` hold their names. Write lines in the middle so that each holds the other's name. Don't type "Halima" or "Kevin" again: use the names of the variables.

Trace your first idea on paper. You have two cups, one with tea and one with milk, and you want to change what's in them. What else do you need?

## When you're stuck

- **`NameError: name 'expected' is not defined`**: you used a name before giving it a value, or you spelled it differently. `Expected` and `expected` are two different names.
- **It prints `expected` and not the number**: take away the quotes. With quotes it's text.
- **`SyntaxError: cannot assign to expression here`** or something like it: the name must be on the left of the `=` and the value on the right.
- **The kata prints the same person twice**: after `january = february`, nothing holds the old January name any more. Give it a third name first.
- **`SyntaxError` when you type `python course.py ...`**: you're still at the `>>>`. Type `exit()` first. That command belongs in the terminal, not in Python.

## Check yourself

1. What does `=` do in Python?
2. What does the line `box + 50`, alone in a file, do to `box`?
3. `a = 5`, then `b = a`, then `a = 9`. What does `b` hold?

<details>
<summary>Answers</summary>

1. It works out the right side, and puts the name on the left on the result.
2. Nothing. Python works out the sum and throws the answer away, because no name was put on it. You need `box = box + 50`.
3. 5. The second line put the name `b` on the value 5. Moving the name `a` to another value doesn't touch `b`.

</details>

## Sources

- [Python tutorial: using Python as a calculator](https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator)
- [Python tutorial: the interactive mode](https://docs.python.org/3/tutorial/interpreter.html#interactive-mode)
- [Ned Batchelder: facts and myths about Python names and values](https://nedbatchelder.com/text/names.html)
