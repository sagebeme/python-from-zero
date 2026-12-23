# Day 13: Project: Meeting Day

## The brief

It's the second Saturday of the month, a little before two. Mama Atieno has the paper book open, and next to it, for the first time, the computer. "Today we do both," she says. "If your machine and my book say the same, I'll believe it."

Members come in, some of them late. Each one brings 500 shillings, or an excuse. At the end, the cash in the box has to be the same as the sum on the screen. Kevin will certainly type `abc` to see what happens.

You've learned everything you need for this. Nothing new comes today. It's the first time that all of it has to work together.

## What you'll use

| What the program must do | Where you learned it |
|---|---|
| ask, and turn an answer into a number | `input`, `int` (Day 5) |
| refuse a bad answer and ask again | `while`, `break`, `isdigit` (Day 9) |
| do the same for each member | `for`, `range`, `+=` (Day 10) |
| decide who pays what | `if`, `elif`, `else` (Day 7), `and`, `or` (Day 8) |
| show a tidy summary | f-strings (Day 3), `:,` (Day 4), `:>8` (Day 11) |

**How to build something bigger.** Nobody writes a program like this from top to bottom and then runs it. Write one small piece, run it, see that it works, and only then write the next. If something breaks, you know where: in the few lines you've written since the last run.

**Collecting names in a text.** The summary says who still has to pay. Start with an empty text and add to it:

```python
to_pay = ""
for name in "ABC":
    if to_pay == "":
        to_pay = name
    else:
        to_pay = to_pay + ", " + name
print(to_pay)
```

```output
A, B, C
```

The first name comes without a comma, and all the others with one in front.

## Predict first

Somebody types `abc`, then `15`, then `3`. How many times is the question asked, and what's on the last line?

```text
while True:
    answer = input("How many came? ")
    if answer.isdigit() and int(answer) <= 12:
        break
    print("Again, please.")
print(answer * 2)
```

<details>
<summary>What it prints</summary>

```text
How many came? abc
Again, please.
How many came? 15
Again, please.
How many came? 3
33
```

Three times. `abc` isn't digits, so Python doesn't even try `int`. 15 is digits, but it's more than 12. And 3 is fine. The last line shows `33`, because `answer` is still text (Day 5).

</details>

## Steps

1. `cash.py`: warm up with one careful question. Ask how much cash is in the box, until the answer is a whole number. For anything else, print `Please type a whole number.` Then print `Cash: KES 1,050`. You'll need these lines again in `meeting.py`.
2. `meeting.py`, **the number**. Ask how many members came. Accept 0 to 12, and otherwise print `Please type a whole number from 0 to 12.` and ask again. Run it, and try `abc`, `-1`, `13` and an empty answer.
3. **Each member.** For each one who came, ask three things, in this order: the name, whether they paid the 500 (`yes` or `no`), and whether they were late (`yes` or `no`). If an answer isn't `yes` or `no`, print `Please type yes or no.` and ask that question again. `YES` is fine too.
4. **The money.** Everybody who paid adds 500 to the contributions. Everybody who was late adds 50 to the fines. (Late fines are paid at the door, so they're always in the box, even if somebody hasn't paid the 500.) Print the totals and compare them with the paper.
5. **The cash.** Ask for the cash in the box, as in `cash.py`, after all the members.
6. **The summary**, at the very end. With Halima (paid, on time), Kevin (not paid, late) and Musa (paid, on time), and 1,000 shillings in the box:

   ```text
   ==============================
   Came:               3 of 12
   Contributions:   KES  1,000
   Late fines:      KES     50
   Total:           KES  1,050
   Cash in the box: KES  1,000
   Still to pay: Kevin
   KES 50 is missing.
   ```

   - If everybody has paid, it says `Still to pay: nobody`.
   - The last line is `KES 50 is missing.` if there's too little, `KES 50 too much.` if there's too much, and `The cash is right.` if it's the same.
   - The words, the numbers and the order count. The spaces between them are up to you.
7. Check your work, and then play a whole meeting yourself:

   ```bash
   python course.py run 13 meeting.py
   python course.py test 13
   ```

This is a longer day than the others. If you stop after step 4 and go on tomorrow, that's a good place.

## The kata: Dots to the Edge

Printed receipts have dots between the name and the price, so that the eye doesn't slip to the wrong line. In `kata.py`, print one such line for `name` and `amount`. The whole line is always 30 characters long:

```text
Halima...............KES 1,500
```

How many dots are there? It's 30, minus the length of what's on the left, minus the length of what's on the right.

## When you're stuck

- **`ValueError` when I type `abc`**: `int()` runs before `isdigit()` has said yes. Check first, then turn it into a number.
- **The total is 500 or 0, whatever I type**: a line like `contributions = 0` is inside the loop. It belongs above it.
- **It asks for one member too few**: `range(1, came + 1)`.
- **It accepts everything for yes or no**: `answer == "yes" or "no"` is always true (Day 8). And "neither yes nor no" is `answer != "yes" and answer != "no"`, with `and`.
- **`break` leaves the wrong loop**: it leaves only the loop it's directly in. The `for` around it goes on.
- **I'm lost**: put a `print` in the middle to show what your names hold, like `print(number, contributions, fines)`. Take it out when you've found the mistake.

## Check yourself

1. Mzee Ouma asks: "And what if nobody comes?" What does your program do with 0?
2. Why does the program ask for the cash, when it has already worked out the total?
3. What happens if Njeri types `yes` for somebody who hasn't paid? Can your program notice?

<details>
<summary>Answers</summary>

1. `range(1, 1)` is empty, so it asks about no members. The totals are 0, and it says `Still to pay: nobody`. Good programs work for nothing, too.
2. To have two answers that don't depend on each other: what should be there, and what is there. If they're the same, both are probably right.
3. Not from the answer itself. `yes` is a perfectly good answer. But then the cash doesn't match, and the last line says that KES 500 is missing. That's what question 2 is about.

</details>

## Sources

- [Python tutorial: more control flow tools](https://docs.python.org/3/tutorial/controlflow.html)
- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python tutorial: fancier output formatting](https://docs.python.org/3/tutorial/inputoutput.html#fancier-output-formatting)

You've finished Phase 1. In thirteen days you went from one `print` to a program that people can use. You may have noticed that you wrote nearly the same careful question four times in `meeting.py`. That's what tomorrow is about: write it once, and give it a name.
