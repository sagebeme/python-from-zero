# Day 19: One List, Two Names

## The brief

Njeri, the secretary, wanted to try something: what would the list look like without Kevin? She made "a copy", took his name out, and closed the laptop. At the next meeting Kevin was gone from the real list too. Nothing was broken. Python did exactly what she wrote.

This is the mistake that surprises almost everybody once. After today it won't surprise you.

## What you'll use

On Day 2 you learned that `=` puts a name on a value. A list is a value too, and **`=` never copies it**. It only adds a second name:

```python
members = ["Halima", "Kevin"]
trial = members
trial.remove("Kevin")
print(members)
```

```output
['Halima']
```

There was only ever one list. Think of a person with a nickname: if "Kev" gets a haircut, Kevin has short hair.

To get a second list, ask for one:

```python
members = ["Halima", "Kevin"]
trial = members.copy()
trial.remove("Kevin")
print(members)
print(trial)
```

```output
['Halima', 'Kevin']
['Halima']
```

**Equal, or the same one?** `==` asks whether two lists hold equal things. `is` asks whether they're one and the same list.

```python
a = ["Halima", "Kevin"]
b = a
c = a.copy()
print(a == c, a is c)
print(a == b, a is b)
```

```output
True False
True True
```

**Functions get the same list, not a copy.** The parameter is one more name for it:

```python
def add_guest(names):
    names.append("Guest")


members = ["Halima"]
add_guest(members)
print(members)
```

```output
['Halima', 'Guest']
```

Sometimes you want that. Often you don't, because whoever calls the function doesn't see it coming. The careful way is to make a new list and `return` it (Day 15).

**Why didn't this happen with numbers and text?** They can't be changed at all. `total = total + 500` makes a new number and moves the name `total` to it. Only things that can be changed from inside, like lists, can surprise you.

## Predict first

```python
first = [500, 500]
second = first
first = first + [200]
print(first)
print(second)
```

<details>
<summary>What it prints</summary>

```output
[500, 500, 200]
[500, 500]
```

`first + [200]` makes a **new** list, and `first =` moves the name to it. `second` still names the old one. With `first.append(200)` instead, both would show the 200, because `append` changes the list that's already there.

</details>

## Steps

1. `fix_me.py`: Njeri's program. Change **one line** so that `members` keeps all three names.
2. `lists.py`, `without(names, name)`: return a new list with the first `name` left out. The list that was passed in must stay as it was.
3. `lists.py`, `add_all(names, new_names)`: put every one of `new_names` at the end of `names` itself, and return nothing. This one changes the list on purpose, and its docstring says so.
4. `lists.py`, `same_list(a, b)`: return `True` only when `a` and `b` are one and the same list.
5. Check your work:

   ```bash
   python course.py test 19
   ```

## The kata: Two Weeks

In `kata.py`, write `next_week(rota)`. `rota` lists who cooks, in order. Return next week's order: the first person goes to the end, everybody else moves up. This week's list must not change. An empty rota gives an empty list.

`next_week(["Halima", "Kevin", "Njeri"])` returns `["Kevin", "Njeri", "Halima"]`.

## When you're stuck

- **My function returns `None`**: `append` and `remove` change the list and return nothing. `return names.remove(name)` therefore returns `None`. Change the copy on one line, and return it on the next.
- **The test says my list changed**: you called `remove` on the parameter. Copy it first.
- **`add_all` does nothing**: `names = names + new_names` only moves the name *inside* the function. Use `append` in a loop.
- **I want to see it**: print `id(a)` and `id(b)`. It's a number for each thing in memory. The same number means the same thing.

## Check yourself

1. `b = a` and then `b.append(1)`. Did `a` change?
2. `b = a.copy()` and then `b.append(1)`. Did `a` change?
3. A function changes the list it was given. What should its docstring say?

<details>
<summary>Answers</summary>

1. Yes. `a` and `b` are two names for one list.
2. No. `copy` made a second list.
3. That it changes it. Whoever calls the function can't see it otherwise.

</details>

## Sources

- [Python FAQ: why did changing list `y` also change list `x`?](https://docs.python.org/3/faq/programming.html#why-did-changing-list-y-also-change-list-x)
- [Python tutorial: more on lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
- [Ned Batchelder: facts and myths about Python names and values](https://nedbatchelder.com/text/names.html)
