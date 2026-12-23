# Day 8: This and That

## The brief

Halima wants a loan for her tailoring shop. She has saved enough. "And do you still have the old loan?" asks Mama Atieno. The rules ask for two things at once: enough savings, **and** no other loan. Mzee Ouma looks up. "And what if only one of them is true?"

Yesterday you asked one question at a time. Today you put questions together.

## What you'll use

### True and False

A comparison gives a value, like a sum does. There are only two such values: `True` and `False`. They're called **booleans**. You can put a name on one:

```pycon
>>> 20 > 0
True
>>> is_late = 20 > 0
>>> is_late
True
>>> "Kevin" == "kevin"
False
```

They have a capital letter and no quotes. A boolean can stand alone after `if`: `if is_late:` reads almost like English.

### and, or, not

```python
savings_ok = True
has_loan = True
print(savings_ok and has_loan)
print(savings_ok or has_loan)
print(not has_loan)
print(savings_ok and not has_loan)
```

```output
True
True
False
False
```

- **`and`**: true only if **both** sides are true.
- **`or`**: true if **at least one** side is true. Both is fine too.
- **`not`**: turns it around.

| `a` | `b` | `a and b` | `a or b` |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

Python reads from left to right and stops as soon as it knows the answer. In `a and b`, if `a` is false, it doesn't look at `b` at all. You'll use that tomorrow.

When you mix `and` and `or`, put brackets around what belongs together. Python does `and` first, and readers don't always remember that.

### Between two numbers

You can write this as in school:

```pycon
>>> came = 9
>>> 0 <= came <= 12
True
>>> 0 <= 15 <= 12
False
```

### Is it in there?

**`in`** asks whether a piece of text is somewhere inside another one:

```pycon
>>> "Yusuf" in "Halima Yusuf"
True
>>> "yusuf" in "Halima Yusuf"
False
>>> "yusuf" in "Halima Yusuf".lower()
True
>>> "Kevin" not in "Halima Yusuf"
True
```

Capitals count. If they shouldn't matter, turn the text into small letters first (`lower`, Day 3), and look for small letters.

### A trap for everybody

In English you say "if the answer is yes or y". In Python, this is wrong:

```python
answer = "no"
if answer == "yes" or "y":
    print("Confirmed")
```

```output
Confirmed
```

Python reads it as `(answer == "yes") or ("y")`. The right side is only a text, with no comparison, and Python counts every text that isn't empty as true. So the whole is always true. Write the full question on **both** sides:

```python
answer = "no"
if answer == "yes" or answer == "y":
    print("Confirmed")
else:
    print("Not confirmed")
```

```output
Not confirmed
```

## Predict first

```python
came = 8
agreed = 4
enough = came >= 8
print(enough and agreed > 4)
print(enough or agreed > 4)
print(not enough)
```

<details>
<summary>What it prints</summary>

```output
False
True
False
```

`enough` is True, because 8 is at least 8. `agreed > 4` is False, because 4 isn't more than 4. True **and** False is False. True **or** False is True. And `not True` is False.

</details>

## Steps

1. `loan.py`: ask three things, in this order: the savings, the amount, and whether they have a loan now (`yes` or `no`). Print `Loan approved.` if the amount is at most three times the savings and they have no loan. Otherwise print `Loan refused.`
2. `vote.py`: Umoja has 12 members. Ask how many are present, and then how many agree. Rule 10 says that at least two thirds of all members must be present, which is 8, and that more than half of those present must agree. Print one of these:

   ```text
   Not enough members present.
   The group agrees.
   The group doesn't agree.
   ```

   To ask "more than half" without a float, turn it around: is two times `agree` more than `present`?
3. `message.py`: ask for a message. An M-Pesa payment has the words `confirmed` and `you have received` in it. If both are there, in capitals or not, print `This looks like a payment.` Otherwise print `This isn't a payment.` (It only *looks* like one. Anybody can type these words. Mama Atieno still checks the balance.)
4. `fix_me.py`: members who miss a meeting without telling Njeri pay 100. The program never gives a fine, whatever you type.
5. Check your work:

   ```bash
   python course.py run 8 message.py
   python course.py test 8
   ```

   To try `message.py`, paste this: `TLC4K7QX2M Confirmed. You have received Ksh500.00 from HALIMA YUSUF 0700000105 on 12/12/26 at 1:41 PM.`

## The kata: The 29th of February

Musa was born on the 29th of February and asks which years have that day. They're called leap years:

- a year that can be divided by 4 is a leap year,
- but a year that can be divided by 100 isn't,
- unless it can be divided by 400. Then it is one after all.

In `kata.py`, ask for a year, and print `2028 has a 29 February.` or `2027 has no 29 February.` A number can be divided by 4 if nothing is left over: `year % 4 == 0` (Day 4). Try to do it with a single `if`.

## When you're stuck

- **It always says yes**: look for `== "yes" or "y"`. Each side of `or` needs its own comparison.
- **`NameError: name 'true' is not defined`**: it's `True`, with a capital.
- **`message.py` doesn't find the words**: did you use `lower()` on the message, and look for small letters only?
- **The vote is wrong for 8 present and 4 who agree**: four of eight is exactly half. The rule says *more than* half.
- **Too many conditions on one line**: give each a name first, like `enough_savings = amount <= savings * 3`. Then the `if` is easy to read.

## Check yourself

1. When is `a or b` false?
2. Is `"Ali" in "Halima"` true?
3. How do you write "the fine is 50 or 100" in Python?

<details>
<summary>Answers</summary>

1. Only when both are false.
2. No. `Halima` has `ali` with a small a, and capitals count. `"ali" in "Halima"` is true, although Ali and Halima are two different people. `in` looks for letters, not for whole names.
3. `fine == 50 or fine == 100`. Not `fine == 50 or 100`.

</details>

## Sources

- [Python documentation: `and`, `or`, `not`](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not)
- [Python documentation: what counts as true](https://docs.python.org/3/library/stdtypes.html#truth-value-testing)
- [Python tutorial: more on conditions](https://docs.python.org/3/tutorial/datastructures.html#more-on-conditions)
