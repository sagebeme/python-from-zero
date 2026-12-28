# Day 6: Read the Red Text

## The brief

Njeri ran one of your programs, saw a screen full of red text, and closed the laptop. "I broke it," she said. She didn't. A program that stops with an error is telling you, quite exactly, what it couldn't do and where.

People who write programs for a living see such messages every day, many times. The difference is that they read them. Today you'll repair five broken programs, and the messages will tell you how.

## What you'll use

### How to read it: from the bottom up

Here's a small file, `report.py`:

```text
1   # Money from the December meeting
2   total = 6100
3   print("Total: " + total)
```

And this is what Python says when you run it:

```text
Traceback (most recent call last):
  File "report.py", line 3, in <module>
    print("Total: " + total)
TypeError: can only concatenate str (not "int") to str
```

This is a **traceback**: the trace that leads back to the mistake. Read it from the bottom:

1. **The last line says what went wrong.** Before the colon is the kind of error, `TypeError`. After it comes the explanation.
2. **The line above shows the code** where Python stopped. You may see `~~~` and `^^^` under it. They point at the exact place.
3. **Above that is where it is**: the file and the line number. Your own screen shows a longer path in front of `report.py`.

Now you know: in line 3, something with text and a number. `"Total: "` is text and `total` is a number, and `+` can't mix them. The cure is an f-string.

### The four you'll meet most

**`SyntaxError`**: Python can't read the file. It's like a sentence without an end. A bracket, a quote or a colon is missing. Python reads the whole file before it starts, so **nothing** runs, not even the lines above. (The message starts without the word `Traceback`. You still read it from the bottom.)

```python
print("Umoja")
print("Total: 6100"
```

```output
SyntaxError: '(' was never closed
```

**`NameError`**: you used a name that doesn't exist. It's nearly always a spelling mistake, or missing quotes.

```python
total = 6100
print(totl)
```

```output
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

**`TypeError`**: the right idea with the wrong kind of value, like adding text to a number.

```python
print("500" + 50)
```

```output
TypeError: can only concatenate str (not "int") to str
```

**`ValueError`**: the right kind of value, but Python can't do anything with this one. `int` wants text, and it got text, but this text isn't a number.

```python
print(int("five hundred"))
```

```output
ValueError: invalid literal for int() with base 10: 'five hundred'
```

### Two warnings

**The line number is where Python noticed, not always where you went wrong.** If line 3 looks perfect, look at the lines above it. Perhaps a name was given the wrong value there.

**Python stops at the first error.** Mend it, run again, and another one may appear. That isn't a step back. It means that the program got further than before.

And one mistake gives no red text at all: the program runs and says something wrong. For those you have the tracing table (Day 2).

## Predict first

What's shown here before the program stops, and what kind of error is it?

```python
print("Contributions")
came = "9"
print(came * 2)
print(came + 2)
print("Done")
```

<details>
<summary>What it prints</summary>

```output
Contributions
99
TypeError: can only concatenate str (not "int") to str
```

`came` is text, because of the quotes. Text times 2 is allowed: it's the text twice. Text plus a number isn't. Python stops there, so `Done` is never shown. The lines before the error did their work.

</details>

## Steps

1. `quiz.py`: read these two messages, and write your answers in the file. No running needed.

   Message A:

   ```text
   Traceback (most recent call last):
     File "fines.py", line 7, in <module>
       print(f"Fines: {fins}")
   NameError: name 'fins' is not defined. Did you mean: 'fines'?
   ```

   Message B:

   ```text
   Traceback (most recent call last):
     File "came.py", line 4, in <module>
       came = int(answer)
   ValueError: invalid literal for int() with base 10: 'nine'
   ```

2. Now four broken files, with one mistake each. For each: run it, read the message from the bottom up, say aloud what it means, mend it, and run it again. The first comment says what it should print.
   - `fix_syntax.py`
   - `fix_name.py`
   - `fix_type.py`
   - `fix_value.py`
3. Check your work:

   ```bash
   python course.py run 6 fix_syntax.py
   python course.py test 6
   ```

## The kata: One After the Other

`kata.py` has **three** mistakes, of three different kinds. You'll see only one message at a time. Mend, run, read, and go on until it prints:

```text
Kevin pays:
KES 550
```

Don't type 550 anywhere. The program has to work it out.

## When you're stuck

- **The message changed after I mended something**: good. The first mistake is gone, and this is the next one.
- **The line in the message looks fine**: look one line higher, or find the line where the name in the message got its value.
- **I see only the bottom of the message**: scroll up in the terminal. The bottom line is the most important one, though.
- **The same message comes again and again**: did you save the file?
- **I don't understand the last line at all**: copy it into a search engine, without the names from your own program. Somebody has asked about it before.
- **I want to ask an AI chat app**: try first, then ask it to *explain* the message, not to mend your file. [Learning with AI tools](../../WORKING-WITH-AI.md) has good questions to ask.

## Check yourself

1. Which line of a traceback do you read first?
2. A file has a `SyntaxError` in line 20. Do lines 1 to 19 run?
3. What's the difference between `int("abc")` and `"abc" + 1`?

<details>
<summary>Answers</summary>

1. The last one. It says what went wrong.
2. No. Python reads the whole file first, and can't, so nothing runs. With the other three kinds, the lines before the error do run.
3. `int("abc")` is a `ValueError`: text is the right kind, but this text is no number. `"abc" + 1` is a `TypeError`: text and a number can't be added, whatever is in them.

</details>

## Sources

- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python documentation: the built-in exceptions](https://docs.python.org/3/library/exceptions.html#concrete-exceptions)
