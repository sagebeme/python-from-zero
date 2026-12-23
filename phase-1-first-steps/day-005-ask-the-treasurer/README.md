# Day 5: Ask the Treasurer

## The brief

Your programs so far know everything in advance. If nine members come and not twelve, somebody has to open the file and change a number. Mama Atieno won't do that. "Let it ask me," she says. "I'll tell it."

Today your programs ask questions and use the answers.

## What you'll use

### Asking

**`input`** shows a question, waits until the person has typed something and pressed `Enter`, and gives you what they typed. You put a name on it, like on any other value:

```python
name = input("What's your name? ")
print(f"Karibu, {name}!")
```

When you run this and type Halima, the screen looks like this:

```text
What's your name? Halima
Karibu, Halima!
```

The space before the last quote is there on purpose. Without it, the answer sticks to the question.

A program that waits looks as if nothing is happening. If yours seems to have stopped, it may be waiting for you.

### The answer is always text

This is the most important sentence of the day: **`input` always gives you a string**, even when somebody types a number. And with strings, `+` puts things next to each other (Day 3):

```python
first = "500"
second = "200"
print(first + second)
```

```output
500200
```

That's what would happen if you asked for two payments and added them. Nobody paid half a million.

### Turning text into a number

**`int()`** takes a text made of digits and gives you the number:

```pycon
>>> int("500")
500
>>> int("500") + int("200")
700
>>> int(" 42 ")
42
```

So the usual way to ask for a number takes two lines:

```python
answer = input("How many members came? ")
came = int(answer)
print(f"We expect KES {came * 500:,}.")
```

If somebody types 9:

| Line | `answer` | `came` |
|---|---|---|
| 1 | `"9"` (text) | (not there yet) |
| 2 | `"9"` (text) | 9 (a number) |
| 3 | `"9"` (text) | 9, and it shows `We expect KES 4,500.` |

You can also do both in one line. Python works from the inside out: first `input`, then `int`.

```python
came = int(input("How many members came? "))
```

There are two brackets at the end, one for `input` and one for `int`.

### When it isn't a number

If somebody types `nine`, `int` can't do its work, and the program stops with red text:

```python
came = int("nine")
```

```output
ValueError: invalid literal for int() with base 10: 'nine'
```

That's all right for today. Tomorrow you'll learn to read such messages, and on Day 9 your program will ask again in place of stopping.

## Predict first

Somebody types `5`. What's shown?

```text
answer = input("How many? ")
print(answer * 3)
print(int(answer) * 3)
```

<details>
<summary>What it prints</summary>

```text
How many? 5
555
15
```

`answer` is the text `"5"`, and a text times three is that text three times (Day 3). On the last line, `int(answer)` is the number 5.

</details>

## Steps

1. `greet.py`: ask for a name, and greet that person: `Karibu, Halima!`
2. `collect.py`: ask two questions, in this order: how many members came, and how many of them came late. Everybody who came pays 500, and everybody who was late pays 50 more. With 9 and 2, it ends with:

   ```text
   We collect KES 4,600
   ```

3. `loan.py`: ask how much somebody wants to borrow. A loan costs 10 percent, once, and is paid back in three months. With 1000, it shows:

   ```text
   Interest: KES 100
   To pay back: KES 1,100
   Each month: KES 366
   Left over for the last month: KES 2
   ```

   **Interest** is what borrowing costs. For the percentage, multiply by 10 first and then use `// 100` (Day 4).
4. `fix_me.py`: run it and type 500 and 200. Then mend it.
5. Check your work:

   ```bash
   python course.py run 5 collect.py
   python course.py test 5
   ```

   The tests type the answers for you. How you word the questions is up to you.

## The kata: How Late Is That?

Kevin says he'll be "135 minutes late". In `kata.py`, ask for a number of minutes and show it in hours and minutes:

```text
2 hours and 15 minutes
```

An hour has 60 minutes. For 45, the answer is `0 hours and 45 minutes`. Don't worry about writing "1 hour" without the s.

## When you're stuck

- **`TypeError: can only concatenate str (not "int") to str`**: an answer is still text, and you're adding a number to it. Put `int()` around it.
- **`TypeError: unsupported operand type(s) for //: 'str' and 'int'`**: the same mistake, but with a division.
- **`ValueError: invalid literal for int() with base 10`**: what was typed isn't a whole number. `1,000`, `12.5` and an empty answer don't work either.
- **`SyntaxError: '(' was never closed`**: count the brackets in `int(input("..."))`. Each `(` needs its `)`.
- **`EOFError: EOF when reading a line`** in a test: your program asks more questions than the lesson says.

## Check yourself

1. Somebody types `12`. What does `input` give you?
2. Why does `int("1,000")` fail?
3. `total = int(input("Total? "))`. What happens first?

<details>
<summary>Answers</summary>

1. The text `"12"`, not the number. Only `int()` makes a number of it.
2. The comma isn't a digit. People write it to read more easily, but `int` doesn't accept it. (On Day 25 you'll learn how to take it out.)
3. `input` asks and gives back a text. Then `int` turns it into a number. Then the name `total` is put on it.

</details>

## Sources

- [Python documentation: `input`](https://docs.python.org/3/library/functions.html#input)
- [Python documentation: `int`](https://docs.python.org/3/library/functions.html#int)
