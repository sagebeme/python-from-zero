# Day 7: It Depends

## The brief

Kevin arrives at 14:20 and wants to know what he pays. "It depends," says Mama Atieno. "Are you late? Then it's 50 more." So far your programs do the same thing for everybody. They can't say "it depends".

Today they learn to choose. It's the first time that some lines of your program run and others don't.

## What you'll use

### A question with two answers

**`if`** asks a question. If the answer is yes, Python does the lines below it. **`else`** is for all other cases.

```python
minutes = 20
if minutes > 0:
    print("You're late.")
    print("Fine: KES 50")
else:
    print("You're on time.")
print("Karibu!")
```

```output
You're late.
Fine: KES 50
Karibu!
```

Look at the shape:

- There's a colon `:` at the end of the `if` line and of the `else` line.
- The lines that belong to it start with **4 spaces**. This is called **indentation**, and in Python it's not decoration. It's how Python knows which lines belong to the `if`.
- `print("Karibu!")` isn't indented, so it belongs to nobody. It runs in every case.

Most editors put in the 4 spaces for you when you press `Enter` after a colon.

### Comparing

| You write | It asks |
|---|---|
| `a > b` | is a more than b? |
| `a < b` | is a less than b? |
| `a >= b` | is a at least b? (more, or the same) |
| `a <= b` | is a at most b? (less, or the same) |
| `a == b` | are they equal? |
| `a != b` | are they different? |

One `=` puts a name on a value (Day 2). Two, `==`, ask a question. Everybody mixes them up at first, and Python complains when you do.

You can compare text with `==` too, and capitals count: `"Late" == "late"` is not true.

### More than two cases

**`elif`** is short for "else if". Python goes from top to bottom, takes the **first** one that's true, and skips the rest.

```python
savings = 6000
if savings >= 10000:
    print("Gold")
elif savings >= 5000:
    print("Silver")
elif savings >= 1000:
    print("Bronze")
else:
    print("Welcome")
```

```output
Silver
```

6,000 is also at least 1,000. But Python has already found its answer and doesn't look further. So the **order** matters.

### Tracing a program that chooses

Your table gets one more column: is it true?

| Line | Question | True? | What happens |
|---|---|---|---|
| 1 | | | `savings` is 6000 |
| 2 | `6000 >= 10000` | no | go to the next one |
| 4 | `6000 >= 5000` | yes | do line 5, show Silver |
| 6 to 9 | | | skipped, without asking |

## Predict first

```python
came_at = 1400
if came_at > 1400:
    print("Late")
    print("KES 50")
print("KES 500")
if came_at == 1400:
    print("Exactly on time")
```

<details>
<summary>What it prints</summary>

```output
KES 500
Exactly on time
```

1400 isn't **more** than 1400, so the first two prints are skipped. `KES 500` isn't indented and always runs. Then a new `if` asks its own question. With `>=` on line 2, somebody who's exactly on time would pay a fine. Always think about the value that's right on the border.

</details>

## Steps

For all of these, change the text you type and run the file several times, once for each case.

1. `late.py`: ask how many minutes after 2 pm somebody came. For more than 0, print `Fine: KES 50`. Otherwise print `No fine. Thank you.`
2. `loan.py`: ask for somebody's savings, and then for the amount they want to borrow. Rule 5 says: up to three times their savings. Print one of these (here with savings of 3000):

   ```text
   Yes. You can borrow KES 9,000.
   No. The most is KES 9,000.
   ```

   The first line shows the amount they asked for. The second shows three times their savings.
3. `absence.py`: ask how somebody came to the meeting. `on time` means `Fine: KES 0`, `late` means `Fine: KES 50`, `absent` means `Fine: KES 100`. For anything else, print `I don't know that word.`
4. `fix_me.py`: a member with 12,000 shillings should get a star, but everybody gets "A good start". Python shows no error. Why does it never reach the other lines?
5. Check your work:

   ```bash
   python course.py run 7 late.py
   python course.py test 7
   ```

## The kata: The Right Greeting

In Kiswahili, the greeting depends on the time of day. In `kata.py`, ask for the hour, a number from 5 to 23, and print the greeting:

| Hour | Greeting |
|---|---|
| 5 to 11 | `Habari ya asubuhi` (good morning) |
| 12 to 15 | `Habari ya mchana` (good afternoon) |
| 16 to 18 | `Habari ya jioni` (good evening) |
| 19 to 23 | `Habari ya usiku` (good night, late evening) |

Three comparisons are enough. Which hours are still possible when Python reaches the second one?

## When you're stuck

- **`SyntaxError: expected ':'`**: the colon at the end of the `if`, `elif` or `else` line is missing.
- **`IndentationError: expected an indented block after 'if' statement`**: the line below the `if` needs 4 spaces in front.
- **`IndentationError: unexpected indent`**: a line has spaces in front, and it doesn't belong to anything.
- **`SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`**: to compare, write `==`. (You don't need `:=` in this course.)
- **`TypeError: '>' not supported between instances of 'str' and 'int'`**: what `input` gave you is still text. Use `int()` (Day 5).
- **Two answers appear and you wanted one**: you used `if` twice. The second one asks again, whatever the first one found. Use `elif`.

## Check yourself

1. What's the difference between `=` and `==`?
2. How many of the lines under an `if`, two `elif`s and an `else` can run in one go?
3. Does a member with savings of exactly 3,000 get a loan of exactly 9,000? Which sign makes sure of it?

<details>
<summary>Answers</summary>

1. `=` puts a name on a value. `==` asks whether two values are equal.
2. The lines under one of them. Python takes the first that's true and skips the others. `else` runs if none was true.
3. Yes, "up to three times" includes three times. So it's `<=`, not `<`.

</details>

## Sources

- [Python tutorial: `if` statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
- [Python documentation: comparisons](https://docs.python.org/3/library/stdtypes.html#comparisons)
