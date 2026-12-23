# Day 12: Pick a Name

## The brief

Four members have offered to host the June meeting. Last year Mzee Ouma pulled a paper out of a hat, and Zawadi, who lost, said the papers weren't folded the same way. "Let the computer do it," says Njeri. "It has no friends."

Today your program does things that you can't predict. You'll also find out how to prove afterwards that nobody cheated.

## What you'll use

### Borrowing a tool

Python comes with many more tools than `print` and `input`. They're kept in boxes called **modules**, and you fetch the box that you need with **`import`**, at the top of the file:

```python
import random

number = random.randint(1, 6)
print(f"You rolled {number}.")
```

Run it a few times, and it shows a different number, for example:

```text
You rolled 4.
```

`random.randint(1, 6)` means: from the box `random`, take the tool `randint`. It picks a whole number from 1 to 6, and **both ends are possible**. (Careful: `range(1, 6)` stops at 5. These two are different.)

### Keep what you picked

Each time Python meets `randint`, it picks **again**. So put a name on the number once, and use the name:

```python
import random

number = random.randint(1, 6)
if number == 6:
    print(f"{number}: you win")
else:
    print(f"{number}: not this time")
```

If you wrote `random.randint(1, 6)` twice, once in the `if` and once in the `print`, you'd have two different dice. The program could say "3: you win".

### From a number to a name

Pick a number, and let `if` and `elif` (Day 7) turn it into a name: 1 is Halima, 2 is Kevin, and so on. On Day 18, when you know lists, there'll be a shorter way.

### Random, and still the same twice

A computer can't really throw dice. It starts from a number, does a long sum with it, and the results look like luck. The number it starts from is the **seed**. Normally Python takes a new seed each time. If you choose it yourself, with `random.seed`, the same "luck" comes back:

```python
import random

random.seed(2027)
first = random.randint(1, 1000)
random.seed(2027)
second = random.randint(1, 1000)
print(first == second)
```

```output
True
```

What's that good for? If the group agrees on the seed **before** the draw, anybody can run the program again and get the same winner. And you can test a program that uses luck.

One warning: for games and draws `random` is fine. For passwords and secret codes it isn't, because somebody clever can work out the next number.

## Predict first

Which of these lines can this program print? Which can't it?

```python
import random

number = random.randint(1, 3)
if number > 3:
    print("A")
elif number >= 2:
    print("B")
else:
    print("C")
```

<details>
<summary>What it prints</summary>

B or C, and never A. `number` is 1, 2 or 3, so it's never more than 3. B comes for 2 and for 3, C only for 1. So B comes about twice as often as C.

You can't say what it will print. But you can say what's possible, and that's how you trace a program with luck in it: one table for each possible number.

</details>

## Steps

1. `host.py`: pick one of these four, each with the same chance: Halima, Kevin, Zawadi, Musa. Print one line, like `Zawadi hosts the June meeting.` Run it ten times.
2. `draw.py`: a draw that can be checked. Ask for a number, turn it into an int, and use it as the seed. Then pick a member number from 1 to 12, with one single `randint`, and print it: `Member 7 gets the first loan.` Run it twice with the same number, and then with another one.
3. `guess.py`: a guessing game. The program picks a secret number from 1 to 20. Then it asks for a guess, again and again, and answers `Too low.` or `Too high.` When the guess is right, it prints this, with the number of guesses that were needed, and stops:

   ```text
   Right. You needed 4 guesses.
   ```

   Build it in small pieces. First pick the secret and print it, so that you can check your program. Then add one guess. Then the loop. At the end, take out the line that gives the secret away.
4. Check your work:

   ```bash
   python course.py run 12 guess.py
   python course.py test 12
   ```

## The kata: A Hundred Tosses

If you toss a coin a hundred times, do you get 50 heads? In `kata.py`, let the program toss it 100 times, count, and print two lines, for example:

```text
Heads: 53
Tails: 47
```

Run it several times. How far from 50 does it get?

## When you're stuck

- **`NameError: name 'random' is not defined`**: `import random` is missing at the top.
- **`AttributeError` that says something about `random` and `randint`**: have you called one of your own files `random.py`? Then Python opens yours in place of its own. Give your file another name.
- **The host isn't always printed**: does your last number have a line of its own? `randint(1, 4)` can give 4.
- **The game says "Too low" for everything**: the secret is picked inside the loop, so it's a new one for each guess. Pick it before the loop.
- **The game never ends, or doesn't count the last guess**: count right after asking, and `break` when the guess is right.

## Check yourself

1. Which numbers can `random.randint(1, 12)` give?
2. How does a seed help Mzee Ouma to trust the draw?
3. With numbers from 1 to 20, which first guess is the cleverest?

<details>
<summary>Answers</summary>

1. All from 1 to 12, with both ends.
2. The group agrees on a number before the draw. Afterwards anybody can run the program with the same number and must get the same member.
3. 10 or 11. Whatever the answer is, about half of the numbers are gone. If you go on halving, you never need more than 5 guesses.

</details>

## Sources

- [Python documentation: `random`](https://docs.python.org/3/library/random.html)
- [Python tutorial: a tour of the standard library](https://docs.python.org/3/tutorial/stdlib.html#mathematics)
