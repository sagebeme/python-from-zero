# Day 33: When Things Go Wrong

## The brief

Your program was adding up forty amounts when it reached one that Njeri had typed as `five hundred`. It stopped with red text, and the other thirty-nine were lost too. Mzee Ouma looked at the screen and asked his usual question: "And what if somebody types a word?"

People type words. Files go missing. A good program expects it, says what's wrong, and goes on with the rest.

## What you'll use

The red text of Day 6 is an **exception**: Python's way of saying "I can't go on". You can catch one with **`try`** and **`except`**:

```python
for text in ["500", "five hundred", "700"]:
    try:
        print(int(text) + 50)
    except ValueError:
        print(f"Not a number: {text}")
```

```output
550
Not a number: five hundred
750
```

Python tries the first part. If a `ValueError` happens there, it jumps to the `except` part at once, and carries on after it. If nothing goes wrong, the `except` part is skipped.

To see Python's own message, give the exception a name with `as`:

```python
try:
    open("box.txt", encoding="utf-8")
except FileNotFoundError as error:
    print("Python says:", error)
```

```output
Python says: [Errno 2] No such file or directory: 'box.txt'
```

### Two more parts

```python
def check(text):
    try:
        amount = int(text)
    except ValueError:
        print("not a number")
    else:
        print("good:", amount)
    finally:
        print("next, please")


check("500")
check("soon")
```

```output
good: 500
next, please
not a number
next, please
```

- **`else`** runs only when nothing went wrong. Put the rest of the work here, and keep the `try` part short. Then you know which line you're catching.
- **`finally`** always runs, at the end, whatever happened. It's for tidying up. A `with` (Day 29) does this for files, so you won't need it often.

### Catch only what you expect

This is the most important part of today. `except:` with nothing after it catches **everything**, also your own typing mistakes:

```python
total = 500
try:
    print(totl + 100)
except:
    print("Not a number")
```

```output
Not a number
```

That message is a lie. The real mistake is the name `totl`, and you'd look for it for an hour. With `except ValueError:` you'd have seen `NameError` at once.

So ask: which error do I expect here, and what will I do about it? If you have no good answer, don't catch it. An error nobody catches in a function goes on to whoever called the function, and they may know what to do.

## Predict first

```python
def share(total, people):
    try:
        print("sharing")
        each = total // people
        print("done")
    except ZeroDivisionError:
        print("nobody is here")
    return "end"


print(share(1000, 0))
```

<details>
<summary>What it prints</summary>

```output
sharing
nobody is here
end
```

The line with `//` fails, so `done` is never printed. Python doesn't go back to it afterwards.

</details>

## Steps

1. `fix_me.py`: Njeri's program says that every amount is bad. First make the `except` catch only `ValueError`. Run it: the real mistake shows itself. Mend that too.
2. `ask.py`: ask `How much? ` until the answer is a whole number. After a wrong answer print `Please type a number.` At the end print, for example, `Thank you for KES 1,500`. (`{amount:,}` puts in the comma.)
3. `safe.py`, `to_amount(text)`: return the number, or `None` if the text isn't one.
4. `read_amounts(filename)`: return two lists, the good amounts and the bad lines. Skip empty lines. Don't catch the error of a missing file here: this function can't know what to do about it.
5. `report(filename)`: here you do know. Return one sentence, as the docstring describes.
6. Check your work:

   ```bash
   python course.py run 33 ask.py
   python course.py test 33
   ```

## The kata: The First One That Works

Members write the amount in the note, somewhere: `["soon", "", "300"]`. In `kata.py`, `first_number(texts)` returns the first text that's a whole number, as an `int`. If there's none, it returns `None`.

## When you're stuck

- **`SyntaxError: expected 'except' or 'finally' block`**: a `try` can't stand alone. Is the `except` under the `try`, with the same indentation?
- **The program never ends**: in `ask.py`, the `break` is missing, or it's in the `except` part.
- **`UnboundLocalError` after a `try`**: the line that makes the variable failed, so the variable was never made. Use it in `else`.
- **`read_amounts` stops at the first bad line**: the `try` is around the whole loop. Put it inside, around the one line that can fail.
- **`EOFError: EOF when reading a line` in the test**: your program asked once more after a good answer.

## Check yourself

1. Why should the `try` part be short?
2. `to_amount("0")` returns `0`. Why is `if to_amount(text):` a trap?
3. Your function can't do anything about a missing file. What should it do with the error?

<details>
<summary>Answers</summary>

1. So that you catch the error you're thinking of, and not one from another line.
2. `0` counts as false (Day 8), like `None`. Ask `if to_amount(text) is not None:`.
3. Nothing. Let it go on to the caller, who may be able to ask for another file.

</details>

## Sources

- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Python documentation: built-in exceptions](https://docs.python.org/3/library/exceptions.html)
