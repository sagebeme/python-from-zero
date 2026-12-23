# Day 1: Say Hello

## The brief

Mama Atieno is the treasurer of **Umoja**, a savings group in Kisumu. A group like this is called a **chama**: friends who put money together every month and lend it to each other. She has kept its money in a paper book for nineteen years. You've promised to help her with a computer.

Before it can count money, the computer has to do what you say. Today it greets the members.

## What you'll use

A **program** is a list of instructions in a file. **Python** is the language you write them in, and also the name of the program that reads your file and does what it says.

This is a whole program:

```python
print("Karibu!")
```

```output
Karibu!
```

- **`print`** shows something on the screen.
- What it should show goes between the brackets `( )`.
- Text goes between quotes `" "`. The quotes tell Python where the text starts and stops. They aren't shown.

Python reads from the top to the bottom, one line at a time:

```python
# The greeting for the December meeting
print("Karibu!")
print("The meeting starts at 2.")
```

```output
Karibu!
The meeting starts at 2.
```

The line that starts with `#` is a **comment**. It's a note for people. Python skips it.

### Your files

Open the course's folder in your editor. Your files for today are in `phase-1-first-steps/day-001-say-hello/starter`. (No editor or no Python yet? Do [Setting up](../../README.md#setting-up) first.)

To run one of them, type this in the terminal, in the course's folder:

```bash
python course.py run 1 hello.py
```

That's short for two steps: go to the folder of Day 1, and give `hello.py` to Python. Save the file first, or Python reads the old version.

## Predict first

Read this, and say out loud what will appear, before you look. Every day has one of these. Guessing first, even wrongly, is how you learn to read code.

```python
print("one")
# print("two")
print("three")
```

<details>
<summary>What it prints</summary>

```output
one
three
```

The second line starts with `#`, so it's a comment. Python skips it, even though there's an instruction in it.

</details>

## Steps

1. `hello.py`: print exactly `Karibu Umoja!`
2. `meeting.py`: print these three lines, in this order:

   ```text
   Umoja Savings Group
   Next meeting: 9 January 2027
   Bring 500 shillings
   ```

3. `fix_me.py`: this one has two mistakes. Run it, read what Python says, and mend it until it prints `Asante!` and then `See you next month.`
4. Check your work. **FAILED** isn't bad news. It tells you what's left to do:

   ```bash
   python course.py test 1
   ```

## The kata: A Name Badge

A **kata** is a small puzzle to finish the day with. In `kata.py`, print this badge. The top and bottom are 20 `=` signs, and the name has 4 spaces in front of it:

```text
====================
    MAMA ATIENO
====================
```

## When you're stuck

- **`SyntaxError: '(' was never closed`**: a bracket `(` has no `)`. Python often names the right line, but look at the line above it too.
- **`SyntaxError: unterminated string literal`**: a quote is missing at the end of the text.
- **`NameError: name 'Print' is not defined`**: Python sees a difference between `Print` and `print`. Use small letters.
- **Nothing changed**: did you save the file?
- **The test fails, but it looks right**: compare letter by letter. A missing `!` or a different capital counts.

## Check yourself

1. What does `print()` with nothing between the brackets do?
2. Why does `print(Karibu)` fail when `print("Karibu")` works?
3. Your program has five `print` lines. In which order do they run?

<details>
<summary>Answers</summary>

1. It prints an empty line. That's useful for making space.
2. Without quotes, Python thinks `Karibu` is the *name* of something, and looks for it. There's no such thing, so it stops with a `NameError`. Names come tomorrow.
3. From top to bottom, always.

</details>

## Sources

- [Python documentation: `print`](https://docs.python.org/3/library/functions.html#print)
- [Python tutorial: an informal introduction](https://docs.python.org/3/tutorial/introduction.html)
