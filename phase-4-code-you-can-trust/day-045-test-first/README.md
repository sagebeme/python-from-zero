# Day 45: Test First

## The brief

At the last meeting there was a vote about the new chairs. Seven members were there, all seven said yes, and Njeri wrote "passed". Then Mzee Ouma opened the rules. Rule 10: "Decisions need at least two thirds of all members present, and more than half of those present must agree." Seven of twelve isn't two thirds. The chairs have to wait.

You offer a small program that decides. This time you turn the work around: the test comes first, and the code after it.

## What you'll use

Until now you wrote code and then tested it. The trouble is that you then test what you wrote, not what was asked. **Test first** has three steps, again and again, a few minutes each:

1. **Red.** Write one small test for something the code can't do yet. Run it. It must fail.
2. **Green.** Write the least code that makes it pass. It may be ugly.
3. **Tidy.** Make the code nicer, and run the tests again. They tell you at once if you broke something.

Here's one round, with a function that says how many chairs to put out: one for each member, and two spare. First the test, while the function is still empty:

```python
def chairs(members):
    """Return how many chairs to put out: one for each member, and two spare."""


def test_two_spare_chairs():
    assert chairs(12) == 14


test_two_spare_chairs()
```

```output
AssertionError
```

Red. (Here we call the test ourselves, to show it in one piece. In your files, pytest does that, and it also says `assert None == 14`.) Now the code:

```python
def chairs(members):
    """Return how many chairs to put out: one for each member, and two spare."""
    return members + 2


def test_two_spare_chairs():
    assert chairs(12) == 14


test_two_spare_chairs()
print("green")
```

```output
green
```

**Why see red first?** Because then you know the test can fail (Day 43), and that it fails for the reason you expect. A new test that's green at once either tests nothing, or something that already works.

**Mistakes get the same treatment.** Somebody finds a bug. Before you touch the code, write a test that shows it. See red, mend, see green. The test stays, and the bug can never come back unseen.

**Two thirds, without decimals.** `present / members >= 2 / 3` compares two decimals, and decimals aren't exact (Day 4). Multiply both sides instead, and you stay with whole numbers: `present * 3 >= members * 2`. For 8 of 12: 24 and 24, so it's enough.

## Predict first

Somebody wrote this code to make one test green. Is the function finished?

```python
def decide(members, present, agree):
    return "passed"


assert decide(12, 12, 12) == "passed"
print("green")
```

<details>
<summary>What it prints, and what comes next</summary>

```output
green
```

It's green, and it isn't finished. It's the least code for this one test, and that's allowed. The next test forces the next bit of code: `decide(12, 7, 7)` should be `"too few present"`. The tests pull the code along, step by step.

</details>

## Steps

1. Read the docstring in `votes.py`, and leave the function empty. In `test_votes.py`, write **one** test: twelve members, all present, all agree. Run it and see red:

   ```bash
   python course.py run 45 test_votes.py
   ```

2. Write the least code in `votes.py` that makes it green.
3. Go round again, one test at a time: too few present. Then too few who agree. Test the edges (Day 44): with 12 members, are 7 enough? 8? With 10 present, are 5 enough? 6?
4. One more round: numbers that can't be right are refused with a `ValueError`. More agree than are present, or more are present than the group has.
5. A bug: after the last name on the list of hosts, `next_host` in `rota.py` crashes. Write a test for it in `test_rota.py`, see red, and only then mend it.

   ```bash
   python course.py run 45 test_rota.py
   ```

6. Check everything. We test your code, and we test your tests:

   ```bash
   python course.py test 45
   ```

## The kata: Make It Green

Somebody else did "red" and went home. `test_kata.py` holds the tests, and `kata.py` an empty function, `short_name`. Read the tests to find out what it should do. Then write it. Don't change the tests.

```bash
python course.py run 45 test_kata.py
```

## When you're stuck

- **`assert None == 'passed'`**: that's the red you want at the start. The function is still empty.
- **I wrote five tests, and now everything is red**: put a `#` in front of all but one. One red test at a time.
- **My test is green, but the course says it isn't right**: your test and your code share the same misunderstanding. Read the rule again, word by word: "at least", "more than", "of those present".
- **`IndexError: list index out of range`** in `rota.py`: that's the bug itself. What's `3 % 3`? (Day 4)
- **"votes.py is right here, but your tests don't pass"**: we ran your tests with our `votes.py`. The answer you expect in the test is wrong.

## Check yourself

1. You write a new test, and it's green straight away. What do you do?
2. Why write the least code, when you already know what comes next?
3. When do you tidy: while the tests are red, or while they're green?

<details>
<summary>Answers</summary>

1. Be suspicious. Change the expected answer or break the code for a moment, to see if it can go red at all.
2. Because then every line of code is there for a reason, and there's a test for it.
3. While they're green. Then a red test can only mean that the tidying broke something.

</details>

## Sources

- [Martin Fowler: test-driven development](https://martinfowler.com/bliki/TestDrivenDevelopment.html)
- [Martin Fowler: self-testing code](https://martinfowler.com/bliki/SelfTestingCode.html)
- [pytest: anatomy of a test](https://docs.pytest.org/en/stable/explanation/anatomy.html)
