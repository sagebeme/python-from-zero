# Day 41: Read the Message

## The brief

When a member pays by phone, Mama Atieno gets a message like this one:

```text
TLC4K7QX2M Confirmed. You have received Ksh500.00 from HALIMA YUSUF 0700000105 on 12/12/26 at 1:41 PM. New M-PESA balance is Ksh23,400.00.
```

Who, how much, when: it's all in there. She copies it into her book by hand, forty times a month. The messages always have the same shape, and a computer is good at shapes.

## What you'll use

A **regular expression** describes the shape of a text. People say **regex** or **pattern**. The module is `re`:

```python
import re

message = "You have received Ksh500.00 from HALIMA YUSUF 0700000105"
match = re.search(r"Ksh(\d+)", message)
print(match.group(0))
print(match.group(1))
print(re.search(r"Ksh(\d+)", "Habari, Mama"))
```

```output
Ksh500
500
None
```

`Ksh` stands for itself. `\d` means "a digit", and `+` means "one or more of those". The part in brackets is a **group**: a piece you want to have. `group(1)` is the first group, and `group(0)` is everything that matched. If nothing matches, you get `None`. Write an `r` in front of the quotes, so that Python leaves the `\` alone (Day 30).

| Pattern | Means |
|---|---|
| `\d` | a digit |
| `.` | any one character |
| `\.` | a real dot |
| `[A-Z0-9]` | one of these: a capital or a digit |
| `[\d,]` | a digit or a comma |
| `+` `*` `?` | one or more, none or more, one or none of what's in front |
| `{9}` `{1,2}` | exactly 9, 1 or 2 of what's in front |
| `\b` | the edge of a word |

### Give the pieces names

With five groups, nobody remembers which is number 4. **`(?P<name>...)`** gives a group a name:

```python
import re

pattern = r"(?P<code>[A-Z0-9]{10}) Confirmed\. You have received Ksh(?P<amount>[\d,]+)\.00"
match = re.search(pattern, "TLC4K7QX2M Confirmed. You have received Ksh1,500.00 from")
print(match["code"])
print(int(match["amount"].replace(",", "")))
```

```output
TLC4K7QX2M
1500
```

### Which function?

- **`re.search`** finds the pattern anywhere in the text.
- **`re.fullmatch`** wants the **whole** text to fit. Use it for checking.
- **`re.findall`** gives a list of everything that fits.
- **`re.sub`** replaces. In the new text, `\1` stands for the first group:

```python
import re

print(re.findall(r"\d+", "3 late, 2 absent"))
print(re.sub(r"(\d+)/(\d+)/(\d+)", r"\3-\2-\1", "12/01/27"))
```

```output
['3', '2']
27-01-12
```

A long pattern can be spread over lines. Two texts next to each other inside brackets become one: `(r"abc " r"def")`.

If `split` or `in` can do the job, use them. A regex is hard to read a month later.

### Look inside while it runs

When a program gives a wrong answer, you can put `print` everywhere. Or you stop it in the middle and look around. **`breakpoint()`** does that. It starts the **debugger**, a tool that waits for your commands at `(Pdb)`:

| Type | What happens |
|---|---|
| `p total` | **print** the value of `total`, or of anything else |
| `n` | run the **next** line |
| `c` | **continue** until the next breakpoint, or the end |
| `q` | **quit** |

This is today's `fix_me.py`, with a `breakpoint()` under the line `match = ...`:

```text
> fix_me.py(15)<module>()
-> breakpoint()
(Pdb) p match.group(1)
'500'
(Pdb) c
> fix_me.py(15)<module>()
-> breakpoint()
(Pdb) p match.group(1)
'1'
(Pdb) p message
'Confirmed. You have received Ksh1,500.00 from KEVIN MUTUA'
(Pdb) q
```

The arrow `->` shows the line where the program is waiting. The first message is fine. In the second one, the amount is `'1'`. Now you know which line to look at, and you didn't have to guess. (Python 3.12 waits one line further down. That makes no difference here.)

## Predict first

```python
import re

text = "Paid Ksh1,500.00 today"
print(re.search(r"Ksh(\d+)", text)[1])
print(re.search(r"Ksh([\d,]+)", text)[1])
print(re.search(r"Ksh(.+)", text)[1])
```

<details>
<summary>What it prints</summary>

```output
1
1,500
1,500.00 today
```

`\d+` stops at the comma. The comma isn't a digit. `.+` takes everything it can get, to the end. Say exactly what you want, and the pattern stops where it should.

</details>

## Steps

1. `fix_me.py`: the total should be 2,700. Put in a `breakpoint()`, look at `match.group(1)` for each message as above, and mend the pattern. What does `int` say to the comma? Take the `breakpoint()` out at the end.
2. `messages.py`, `read_message(text)`: use `fullmatch` with named groups on the message above. Return a dictionary with `code`, `amount` (an `int`), `name` (use `.title()`), `phone`, and `when` (a `datetime`, Day 36: `%I` is the hour from 1 to 12, `%p` is AM or PM). Return `None` if the text doesn't fit. Build the pattern piece by piece with `re.search`, and run it after each piece.
3. `find_codes(text)`: all codes in a text. A code has 10 characters, capitals and digits, and starts with a capital.
4. `hide_phones(text)`: `0700000105` becomes `0700***105`. That way you can show a message to others.
5. Check your work:

   ```bash
   python course.py run 41 fix_me.py
   python course.py test 41
   ```

## The kata: Is It a Phone Number?

In `kata.py`, `is_phone(text)` returns `True` if the **whole** text is 10 digits that start with `07` or `01`, and otherwise `False`. A number in the middle of a sentence doesn't count.

## When you're stuck

- **`AttributeError: 'NoneType' object has no attribute 'group'`**: the pattern didn't fit, so there's no match to ask. Check for `None` first. To find out why, make the pattern shorter until it fits.
- **It nearly fits**: count the spaces, and put a `\` in front of every real dot.
- **`re.error` or `PatternError: missing ), unterminated subpattern`**: a bracket is open. A real bracket in the text is written `\(`.
- **The program stops and shows `(Pdb)`**: a `breakpoint()` is still in it. Type `q`, and take it out.
- **`p` shows a `NameError`**: that line hasn't run yet. Type `n` first.

## Check yourself

1. What's the difference between `.` and `\.`?
2. Why `fullmatch` for the message, and not `search`?
3. The pattern accepts a message. Does that prove that the money came?

<details>
<summary>Answers</summary>

1. `.` is any character, and `\.` is a real dot. `Ksh500.00` also fits `Ksh500x00` if you forget the `\`.
2. With `search`, a message with something in front or behind would pass too, such as a forwarded one that somebody changed.
3. No. Anyone can type a text of that shape. It proves only that the shape is right. Mama Atieno compares it with her balance. On Day 76 M-Pesa tells your program itself.

</details>

## Sources

- [Python documentation: regular expression HOWTO](https://docs.python.org/3/howto/regex.html)
- [Python documentation: `re`](https://docs.python.org/3/library/re.html)
- [Python documentation: `pdb`, the debugger](https://docs.python.org/3/library/pdb.html)
