# Day 28: Project: The Members' Book

## The brief

Four weeks ago you printed `Karibu Umoja!`. Today Mama Atieno sits down next to you, opens her paper book, and says: "Show me that yours can do the same."

She wants to add a member, write down a payment, find somebody by half a name, read out the ranking, and see the total. And she wants it to say no when something is wrong. Everything you need is in the last two weeks. There's nothing new to learn today except how to put it together.

## What you'll use

The members' book is a list of dictionaries (Day 23). Each member has `name`, `phone` and `savings`.

### Two files, two jobs

| File | Its job |
|---|---|
| `book.py` | the thinking: functions that add, pay, search and sort. **No `print`, no `input`** |
| `main.py` | the talking: shows the menu, asks, calls the functions, prints the answers |

This is how grown-up programs are built. The thinking can be tested without anyone typing, and the talking can change without breaking the sums. On Day 78, a website will do the talking.

`main.py` gets the functions with a line you know from `import random` (Day 12), except that this time the file is your own:

```python
from book import clean_name, clean_phone

print(clean_name("halima  YUSUF"))
print(clean_phone("+254 700 000 105"))
```

```output
Halima Yusuf
0700000105
```

`from book import ...` opens `book.py` and takes these names from it. Day 35 tells you more. The two cleaning functions from Day 25 are already in `book.py`, so that you can start with the new things. If you like yours better, put yours in.

### Saying no

A function in `book.py` can't print "that number is taken", so it has to say it with what it returns:

- `add_member` returns the new member, or **`None`** if it refused.
- `pay` returns the member who paid, or **`None`** if it refused.

`main.py` looks at the answer and finds the words for it.

## Predict first

```python
from book import add_member

members = []
first = add_member(members, "musa hassan", "0700 000 112")
second = add_member(members, "Somebody Else", "+254700000112")
print(first)
print(second)
print(len(members))
```

<details>
<summary>What it prints</summary>

```output
{'name': 'Musa Hassan', 'phone': '0700000112', 'savings': 0}
None
1
```

Cleaned, the two numbers are the same, so the second member is refused. If you compared the numbers as they were typed, both would get in.

</details>

## Steps

Do `book.py` first, one function at a time, and run the tests after each. **Every phone number that comes in goes through `clean_phone` first.**

1. `find_member(members, phone)`: the member with this number, however it was typed, or `None`.
2. `add_member(members, name, phone)`: add a new member with savings 0, and return them. Refuse (change nothing, return `None`) when the phone number is bad, when somebody has it already, or when the name is empty.
3. `pay(members, phone, amount)`: add the amount to the member's savings and return the member. Refuse when nobody has this number, or when the amount isn't more than 0.
4. `search(members, text)`: a list of the members whose name contains the text, in any case. `"KAM"` finds Njeri Kamau.
5. `ranking(members)`: a new list, the most savings first, equal ones by name.
6. `total_savings(members)`: what they have together.
7. `main.py`: the menu is there. Fill in the choices. These are the lines it prints:

   | Choice | It asks for | It prints |
   |---|---|---|
   | 1 | name, phone | `Added Musa Hassan.` or `Not added. Check the name and the number.` |
   | 2 | phone, amount | `Halima Yusuf now has KES 5,000.` or `Not written down. Check the number and the amount.` |
   | 3 | part of a name | one line each, `Njeri Kamau, 0700000103, KES 6,000`, or `Nobody found.` |
   | 4 | | `1. Njeri Kamau: KES 6,000` and so on |
   | 5 | | `Together: KES 12,000` |
   | 0 | | `Asante!`, and it stops |

   Anything else prints `Please choose 0 to 5.` If the amount isn't a number, the program must not crash: check it with `isdigit()` (Day 25) before you use `int`.

8. Check your work, then hand it to somebody and watch them use it. Don't help. You'll learn a lot:

   ```bash
   python course.py test 28
   python course.py run 28 main.py
   ```

When you stop the program, the changes are gone. The book lives only while the program runs. Saving it is the first thing you'll learn in Phase 3.

## The kata: How Far Are We?

The group is saving for a tent. In `kata.py`, `bar(amount, goal, width)` returns a bar of text. `width` is usually 20. Fill it with `#` for the part that's reached and `-` for the rest, rounding down. More than the goal is a full bar.

`bar(12000, 20000)` returns `############--------`.

## When you're stuck

- **`ModuleNotFoundError: No module named 'book'`**: start it with `python course.py run 28 main.py`. `book.py` must be in the same folder.
- **`ImportError: cannot import name 'pay' from 'book'`**: the function has another name in `book.py`, or you haven't saved the file.
- **`TypeError: 'NoneType' object is not subscriptable`**: you used `member["name"]`, but the function had refused and returned `None`. Check for `None` first.
- **`search` finds nothing for `kam`**: both sides must be in small letters: the text and the name.
- **The menu never ends**: choice 0 needs a `break` (Day 9).
- **It's too much at once**: do one function, test it, then have some tea. That's how everybody does it.

## Check yourself

1. Why does `pay` return the member and not print the new savings?
2. `find_member` cleans the number, and `clean_phone` gives `None` for a bad one. Why does `find_member` still work?
3. Mama Atieno wants the ranking to show the least first. Which file do you change?

<details>
<summary>Answers</summary>

1. So that anyone can use it: the menu, a test, and later a website. Each of them shows it in its own way.
2. No member has the phone number `None`, so nobody is found, and it returns `None`. This only works because `add_member` lets no bad number in.
3. `book.py`. The order is part of the thinking. `main.py` prints whatever comes.

</details>

You've finished Phase 2. You can write functions, and you can choose between a list, a tuple, a dictionary and a set. With that, you can read a good part of the Python in the world.

## Sources

- [Python tutorial: data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python tutorial: modules](https://docs.python.org/3/tutorial/modules.html)
- [Python documentation: sorting techniques](https://docs.python.org/3/howto/sorting.html)
