# Day 54: Project: The Loan Book

## The brief

Halima borrowed 9,000 shillings on 12 December for a second sewing machine. She wants to pay the rest at the March meeting, on the 13th. "Then it costs 200 more," says Mzee Ouma. "The three months are over on the 12th." Halima counts on her fingers. Mama Atieno turns pages.

Loans are where a mistake hurts. One wrong fine, and two friends stop talking. So today you write Umoja's loan book, and for every rule a test that would shout if it broke.

## What you'll use

Everything from Phase 4: tests (43 to 45), classes that keep their rules (46, 47), dataclasses (48) and type hints (51).

### The rules

```text
5. Loans. A member may borrow up to three times their own savings. Only one loan at a time.
6. Interest. A loan costs 10 percent of the amount borrowed, once. Interest is added on the day the loan is given.
7. Repayment. A loan and its interest are paid back within three months.
8. Late repayment. After three months a fine of 200 shillings is added for each month that begins.
```

Rules written for people leave gaps, and a program can't shrug. You asked, and the group decided:

- 10 percent of 1,505 is 150.5. Part of a shilling is dropped, so it's 150.
- A loan given on 30 November is due on 28 February, because there is no 30 February. If a month is too short, its last day counts.
- The due date itself is still in time. The first fine comes the day after.
- Months are always counted from the day the loan was given. That loan of 30 November gets its second fine after 30 March, not after 28 March.
- Members may pay in parts. The fine is the same, whether a lot is still owed or a little.
- The book is written in order. Nobody adds something with an earlier date.

Halima's loan, on one line: 9,000 + 900 interest. She pays 6,000 in February, so 3,900 are left. On 12 March that's still 3,900. On 13 March it's 4,100, and on 13 April 4,300.

### What must never happen

Before writing code about money, write down what must **never** happen. It's a different question from "what should it do?", and it finds different mistakes.

1. A loan is more than three times the member's savings.
2. A member has two open loans.
3. Interest is charged more than once, or not at all.
4. A fine is added up to the due date, or after the loan is paid back.
5. Somebody owes less than nothing. So paying too much is refused.
6. The book is written backwards in time.
7. Something refused leaves a trace.

### Many random actions

Your own examples only cover what you thought of. A computer can also try hundreds of things nobody thought of, and check the list after each one. That's how the test of the account worked on Day 47. Here's a small one, for a jar that must never hold less than nothing:

```python
import random


def take(jar, amount):
    """Return what's left in the jar. If there isn't enough, nothing is taken."""
    if amount > jar:
        return jar
    return jar - amount


chance = random.Random(54)
jar = 1000
for _ in range(500):
    jar = take(jar, chance.randint(0, 300)) + chance.randint(0, 100)
    assert jar >= 0
print("500 actions, and never less than nothing")
```

```output
500 actions, and never less than nothing
```

**`random.Random(54)`** is a source of chance with a starting number, a **seed**. The same seed gives the same numbers every time. So if the test fails today, it fails again tomorrow, in the same place, and you can look for the mistake.

### No clock in the code

Nothing in `loans.py` asks what day it is. The day comes in as `today`. That's why you can test next March now.

## Predict first

```python
from datetime import date

from months import add_months

print(add_months(date(2026, 11, 30), 3))
print(add_months(add_months(date(2026, 11, 30), 3), 1))
print(add_months(date(2026, 11, 30), 4))
```

<details>
<summary>What it prints</summary>

```output
2027-02-28
2027-03-28
2027-03-30
```

Three months and then one more isn't the same as four months. On the way through February, the 30 was lost. That's why the group counts from the day the loan was given.

</details>

## Steps

Take it in this order, and test first (Day 45) where you can. Your tests go in `test_loans.py`.

1. `months.py`, `add_months`. Count the months from 0: December 2026 is month 11, plus 3 is 14. `14 // 12` is one year more, and `14 % 12` is 2, which is March when you count from 0. `calendar.monthrange(2027, 2)[1]` is the number of days in February 2027.
2. `loans.py`, `Loan`: `interest`, `due` and `paid` are short. `fines` counts how many of the dates "3 months after", "4 months after" and so on have passed. If the loan is cleared, no date after that day counts. Then `owed` puts it all together.
3. `LoanBook.lend`: check everything first, then write it down. Copy the savings in `__init__`, so that nobody can change them from outside (Day 47).
4. `LoanBook.repay`: when the last shilling is paid, note the day in `loan.cleared`. Then `owed`, for all of a member's loans.
5. `test_loans.py`: at least one test for each of the seven things. Then one with random actions and a fixed seed. Run your tests as often as you like:

   ```bash
   python course.py run 54 test_loans.py
   ```

6. See the life of Halima's loan. `report.py` is finished, and works when your code does:

   ```bash
   python course.py run 54 report.py
   ```

7. Check everything. We put twelve mistakes into the loan book, one at a time, and see if your tests notice. That can take half a minute:

   ```bash
   python course.py test 54
   ```

## The kata: What Can I Borrow?

Kevin asks: "I've saved 4,000, and I can pay 1,000 a month. How much can I borrow?" In `kata.py`, write `biggest_loan(savings, monthly)`. Three times the savings is the limit. And the loan with its interest must fit into three monthly payments. For him the answer is 2,728, because the interest on it is 272.

Trying every amount is fine. A computer doesn't mind.

## When you're stuck

- **`ValueError` about a day that's out of range**: you asked for 30 February. Take the smaller one of the day and the month's last day: `min(day.day, last)`.
- **The year is wrong for December**: count months from 0 when you calculate, and add the 1 back only at the end.
- **The fine is there one day too early**: `today > due` is true from the day after. `today >= due` already on the day itself.
- **A paid loan owes 200 again next month**: `fines` must stop at `cleared`, not at `today`.
- **"a refused repayment has left a trace"**: something is changed before the last check. All checks first, then all changes.
- **"never 2: nobody ever gets a second loan" wasn't noticed**: test the good case too. After paying everything back, a new loan is allowed.

## Check yourself

1. Why does a test of the rules also need cases that are allowed?
2. Your random test has passed 500 actions. Is the loan book right?
3. Njeri typed a repayment twice. Does the book notice?

<details>
<summary>Answers</summary>

1. A loan book that refuses everything never breaks a "never" rule. It's also useless.
2. It never broke the things you check, in these 500 actions. If you forgot a rule, or misunderstood it, no number of actions will tell you. That's why Mzee Ouma should read your list.
3. Only if the second one is more than what's owed. Two equal payments on one day can both be real. To tell them apart, the book would need the M-Pesa code. On Day 76 you'll see how.

</details>

## Sources

- [Python documentation: `calendar.monthrange`](https://docs.python.org/3/library/calendar.html#calendar.monthrange)
- [Python documentation: `random.Random`](https://docs.python.org/3/library/random.html#random.Random)
- [Hypothesis](https://hypothesis.readthedocs.io/en/latest/), a package that writes random tests like yours, and finds the shortest example that fails
- [pytest: how to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
