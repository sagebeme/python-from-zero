# Day 43: Prove It

## The brief

In November, Njeri tidied up the program that works out the fines. It still ran, with no red text anywhere. But a 50 had become a 100, and Kevin paid double for being late. Nobody noticed for a month, except Kevin, and nobody believed him.

"How do you know it's right?" asked Mama Atieno. You had looked at the screen once, and it looked fine. That isn't knowing. Today you write code that checks your code, in one second, as often as you like.

## What you'll use

You've used tests since Day 1: ours. From today you write your own, with the same tool, **pytest**.

It starts with one word, **`assert`**. It says: "this must be true". If it's true, nothing happens. If it isn't, Python stops with an `AssertionError`.

```python
assert 2 + 2 == 4
print("still here")
assert 2 + 2 == 5, "the sum is wrong"
print("never printed")
```

```output
still here
AssertionError: the sum is wrong
```

A **test** is a function whose name starts with `test_`, with an `assert` in it:

```python
from chama import fine_for


def test_being_late_costs_50():
    assert fine_for("late") == 50
```

You don't call it yourself. pytest looks through the file, finds every function that starts with `test_`, runs each one, and counts. A dot is a test that passed, an `F` one that failed:

```text
.F                                                                       [100%]
________________________ test_staying_away_costs_100 _________________________
>       assert fine_for("absent") == 100
E       AssertionError: assert 50 == 100
E        +  where 50 = fine_for('absent')
```

Read the lines with `E`. On the left is what your code gave (50), on the right what you wanted (100).

### Running your own tests

Your test files end with these two lines:

```python
if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
```

You know the first line from Day 35: it's true when you run this file yourself. Then `pytest.main` starts pytest. `__file__` is the name of this very file, and `-q` means "quiet", a short report. `SystemExit` passes the result on as the exit code (Day 40). So this works on every computer:

```bash
python course.py run 43 test_chama.py
```

### What makes a test good

- **It can fail.** A test that passes whatever the code does is worse than none, because you trust it. So break the code on purpose for a moment, see the test go red, and put it back.
- **You worked out the answer yourself**, from the rules or on paper. Don't copy what the program printed. Then you'd only test that it does what it does.
- **It checks one thing**, and its name says which. `test_being_late_costs_50` tells you what broke. `test_1` doesn't.

A test never proves that everything is right. It proves one example. So choose examples where a mistake would show.

## Predict first

How many tests does pytest run here, and how many pass?

```python
def double(amount):
    return amount + 2


def test_double():
    assert double(2) == 4


def check_double_five():
    assert double(5) == 10


def test_double_zero():
    double(0)
```

<details>
<summary>What happens</summary>

It runs two, and both pass. But `double` is wrong.

- `test_double` picked an unlucky example: 2 + 2 and 2 × 2 are both 4.
- `check_double_five` would have found the mistake, but its name doesn't start with `test_`, so pytest never runs it.
- `test_double_zero` has no `assert`. It calls the function and throws the answer away.

</details>

## Steps

1. Read `chama.py`. It's right, and you don't change it. In `test_chama.py`, write tests for `fine_for`: one for each of the four words.
2. In the same file, test `still_owed`: once for a member who still owes something, and once for a member who has paid too much. Work out the answers on paper first. Then run your file:

   ```bash
   python course.py run 43 test_chama.py
   ```

3. Now see them fail. In `chama.py`, change a 50 to 60, and run the file again. Read the lines with `E`. Then put the 50 back.
4. `shares.py` has a real mistake: money disappears. Don't mend it yet. In `test_shares.py`, write a test that shows it, and one for a sum that leaves **two** shillings over. Run it with `python course.py run 43 test_shares.py` and see red.
5. Mend `split_evenly` in `shares.py`, until your tests are green.
6. Now our tests check yours. We put mistakes into the code, one at a time. Each time, at least one of your tests must fail. If a mistake gets past you, we tell you which one:

   ```bash
   python course.py test 43
   ```

## The kata: Three Sleepy Tests

`savers.py` is right. The three tests in `kata.py` pass, but they'd pass if it were wrong too. Wake them up: keep their names, and give each an `assert` that can fail. Run them with `python course.py run 43 kata.py`.

## When you're stuck

- **`no tests ran`**: the function's name doesn't start with `test_`, or the file has no test yet.
- **`fixture 'fine_for' not found`**: you wrote something between the brackets of the test: `def test_late(fine_for)`. Leave them empty. What can go there comes tomorrow.
- **`ModuleNotFoundError: No module named 'chama'`**: run it with `python course.py run 43 test_chama.py`. That starts it in the right folder.
- **Two tests, but pytest counts one**: they have the same name. The second replaces the first, like any name in Python (Day 2).
- **"They didn't notice: ..."**: your tests are right, but no example would show that mistake. Read which one it is, and add a test for it.

## Check yourself

1. All your tests pass. Is the program right?
2. Why should you see a new test fail at least once?
3. You print `fine_for("absent")`, see `50`, and write `assert fine_for("absent") == 50`. What's wrong with that?

<details>
<summary>Answers</summary>

1. You know it's right for the examples you tested. For the others you still don't know.
2. Because then you know that it can. A test with no `assert`, or with a wrong name, never goes red.
3. The rule says 100. You've copied the mistake into the test, and now the test guards it. The answer has to come from the rules, not from the program.

</details>

## Sources

- [pytest: get started](https://docs.pytest.org/en/stable/getting-started.html)
- [pytest: how to write and report assertions](https://docs.pytest.org/en/stable/how-to/assert.html)
- [Ned Batchelder: getting started testing](https://nedbatchelder.com/text/test0.html)
