# Day 17: Where Names Live

## The brief

The chairman, Mzee Ouma, asked for the total twice. The first time the program said the box held 1,500 shillings, the second time 3,000. "Which is it?" he asked. Nobody had paid anything in between. A function had quietly changed a number outside itself, and did it again the second time.

Today you learn where names live, and how to write functions that give the same answer every time.

## What you'll use

### Inside stays inside

A name you make inside a function belongs to that function. It's **local**. It appears when the function is called and is gone when it ends:

```python
def tea_money(people):
    each_cup = 20
    return people * each_cup


print(tea_money(12))
print(each_cup)
```

```output
240
NameError: name 'each_cup' is not defined
```

That's a good thing. Ten functions can each have their own `total`, and none disturbs the others. A parameter is local too.

### Looking out is allowed

A name made outside all functions is **global**. A function can *read* it. That's handy for values that never change while the program runs. They're called **constants**, and we write them in capital letters at the top of the file:

```python
CONTRIBUTION = 500


def expected(people):
    return people * CONTRIBUTION


print(expected(12))
```

```output
6000
```

If the group agrees on 600 next year, you change one line.

### `=` inside a function makes a new, local name

```python
box = 1000


def collect():
    box = 500
    print("inside:", box)


collect()
print("outside:", box)
```

```output
inside: 500
outside: 1000
```

There are two different variables here, both called `box`. The one inside has no effect on the one outside.

That also explains an error that looks like a mistake by Python:

```python
box = 1000


def collect(amount):
    box = box + amount


collect(500)
```

```output
UnboundLocalError: cannot access local variable 'box' where it is not associated with a value
```

Because there's a `box =` in the function, Python makes `box` local in the **whole** function. So `box + amount` looks for the local one, and it has no value yet.

### The clean way: in through the front door, out through the front door

There is a word, `global`, that lets a function change a name outside. You'll see it in other people's programs. It caused Mzee Ouma's trouble, so we won't use it. Hand in what the function needs, and return what it worked out:

```python
def collect(box, amount):
    return box + amount


box = 1000
box = collect(box, 500)
print(box)
```

```output
1500
```

Now the change happens in a line everybody can see: `box = ...`. The function has no secrets, it's easy to test, and the same input always gives the same answer.

## Predict first

```python
total = 100


def add(amount):
    total = 0
    total = total + amount
    return total


print(add(50))
print(add(50))
print(total)
```

<details>
<summary>What it prints</summary>

```output
50
50
100
```

The `total` inside is made new at 0 for every call. The `total` outside is never touched, because nobody wrote `total = add(...)`.

</details>

## Steps

1. `fix_me.py`: it stops with an `UnboundLocalError`. Give `collect` a second parameter, return the new amount, and use what it returns in the two calls. Don't use `global`. It should print `In the box: KES 1,250`.
2. `money.py`, `expected(members, late)`: what should come in at a meeting: a contribution from every member and a fine from everyone who was late. Use the constants at the top. Don't type 500 or 50 again.
3. `money.py`, `box_after(box, members, late, spent)`: what's in the box after the meeting. Use `expected`. Change nothing outside.
4. Check your work:

   ```bash
   python course.py test 17
   ```

## The kata: Same In, Same Out

`next_receipt` in `kata.py` keeps the last number outside itself, with `global`. Run it: the same call gives a different answer each time. Rewrite it as `next_receipt(last)`. It gets the last number used and returns the text for the next one, always with at least four digits. No `global`, and nothing outside.

`next_receipt(7)` returns `UM-0008`. `next_receipt(1234)` returns `UM-1235`.

A `while` loop can put a `"0"` in front until the text is long enough. `f"{number}"` turns a number into text.

## When you're stuck

- **`UnboundLocalError: cannot access local variable`**: the function has a line `name = ...` for a name you wanted from outside. Make it a parameter.
- **`NameError` for a name I can see in the file**: it was made inside a function, and you're using it outside. Return the value.
- **I call the function, and the number doesn't change**: `collect(box, 500)` alone throws the answer away. Write `box = collect(box, 500)`.
- **The test says "use the constants"**: the test changes `CONTRIBUTION` to another number and looks whether your answer follows.

## Check yourself

1. Two functions both use a variable called `total`. Can they spoil each other's value?
2. What's the difference between reading a global name and changing it, for the person who calls your function?
3. Why is a function that only uses its parameters easier to test?

<details>
<summary>Answers</summary>

1. No, as long as each makes its own with `total = ...` or has it as a parameter. They're two different variables.
2. Reading a constant does no harm. A change is invisible in the call, so the next answer may be different and nobody knows why.
3. You give it values and look at what comes back. Nothing else has to be prepared, and the order of the tests doesn't matter.

</details>

## Sources

- [Python FAQ: what are the rules for local and global variables?](https://docs.python.org/3/faq/programming.html#what-are-the-rules-for-local-and-global-variables-in-python)
- [Python FAQ: why am I getting an UnboundLocalError?](https://docs.python.org/3/faq/programming.html#why-am-i-getting-an-unboundlocalerror-when-the-variable-has-a-value)
- [PEP 8: constants](https://peps.python.org/pep-0008/#constants)
