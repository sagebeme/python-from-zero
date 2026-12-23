# Day 25: Messy Names

## The brief

Njeri types quickly. In her list Halima is `halima  yusuf`, then ` HALIMA YUSUF`, and once `Halima Yusuf ` with a space at the end that nobody can see. Her number is there as `0700 000 105`, `+254700000105` and `254700000105`. To a person that's one Halima. To Python it's three.

Text that people type is always a bit messy. Today you wash it before you use it.

## What you'll use

These all belong to text, and you call them with a dot. **None of them changes the text.** Text can't be changed (Day 19), so they give you a new one, and you have to keep it.

| What | What it gives you |
|---|---|
| `text.strip()` | the text without spaces at both ends |
| `text.lower()` | all small letters |
| `text.capitalize()` | first letter big, all the others small |
| `text.replace(old, new)` | every `old` replaced by `new` |
| `text.startswith("07")` | `True` or `False` |
| `text.isdigit()` | `True` if there are only digits, and at least one |

```python
typed = "  Halima  "
typed.strip()
print(f"[{typed}]")
clean = typed.strip()
print(f"[{clean}]")
print("0700-000-105".replace("-", ""))
```

```output
[  Halima  ]
[Halima]
0700000105
```

The second line does nothing useful: the clean text was made and thrown away. The `[ ]` are a good trick for seeing spaces.

### Taking apart and putting together

**`split`** cuts a text into a list. **`join`** makes a list into one text:

```python
line = "Halima,0700000105,4500"
print(line.split(","))
print("  halima    yusuf ".split())
print(" ".join(["Halima", "Yusuf"]))
print(", ".join(["Halima", "Kevin", "Njeri"]))
```

```output
['Halima', '0700000105', '4500']
['halima', 'yusuf']
Halima Yusuf
Halima, Kevin, Njeri
```

- `split(",")` cuts at every comma. The commas are gone.
- `split()` with nothing in the brackets cuts wherever there are spaces, no matter how many, and ignores those at the ends. It's a great cleaner.
- `join` is written the other way round from what you'd expect: **first what goes in between, then the list.**

Everything `split` gives you is text, `"4500"` too. For sums, turn it into a number with `int` (Day 5). `int(" 4500 ")` doesn't mind the spaces.

### Slices for text

A slice (Day 20) cuts off a beginning: `"254700000105"[3:]` is `"700000105"`.

### One clean form

Decide on **one** form, and turn everything into it at the door. For phone numbers, ours is ten digits, starting with `07` or `01`: `0700000105`. After that, `==` works, and so do your dictionary keys.

And when it can't be cleaned? `07000` isn't a phone number, whatever you do with it. Then our function returns `None`, and the caller can ask again. (Python has a better way to say "this is wrong". It comes on Day 34.) Never guess. A guessed number belongs to somebody else.

## Predict first

```python
name = "kevin mutua"
name.upper()
parts = name.split()
print(name)
print(parts[1].capitalize())
print("-".join(parts))
```

<details>
<summary>What it prints</summary>

```output
kevin mutua
Mutua
kevin-mutua
```

`name.upper()` made a new text that nobody kept, so `name` is still in small letters.

</details>

## Steps

All in `clean.py`:

1. `clean_name(text)`: no spaces at the ends, one space between the names, each name with a capital first letter and the rest small. `"  halima   YUSUF "` becomes `"Halima Yusuf"`. Split, change each part, join.
2. `clean_phone(text)`: return the ten digits, or `None`. Do it in this order:
   - take out all spaces and all `-`
   - if it starts with `+254`, replace that beginning with `0`, and the same for `254`
   - return it only if it's all digits, exactly ten of them, and starts with `07` or `01`. Otherwise return `None`.
3. `read_member(line)`: a line from Njeri's file has a name, a phone number and the savings, with commas between them: `halima yusuf, 0700 000 105, 4500`. Return a member as on Day 23, all clean. If the phone number is bad, return `None`.
4. Check your work:

   ```bash
   python course.py test 25
   ```

There's a method `title()` that looks right for names. Try `"ng'ang'a".title()` and you'll see why we don't use it: it gives `Ng'Ang'A`.

## The kata: Halima, Kevin and Njeri

In `kata.py`, `say(names)` returns the names the way people say them: commas in between, and `and` before the last.

| `names` | `say(names)` |
|---|---|
| `[]` | `nobody` |
| `["Halima"]` | `Halima` |
| `["Halima", "Kevin"]` | `Halima and Kevin` |
| `["Halima", "Kevin", "Njeri"]` | `Halima, Kevin and Njeri` |

## When you're stuck

- **Nothing is cleaned**: `text.strip()` alone on a line changes nothing. Write `text = text.strip()`.
- **`AttributeError: 'list' object has no attribute 'join'`**: it's the other way round: `" ".join(parts)`.
- **`AttributeError: 'list' object has no attribute 'strip'`**: `split` gave you a list. Clean the parts one by one.
- **`0254...` or a number with too many digits**: with `replace("254", "0")` you replace it anywhere, in the middle too. Ask `startswith`, then cut with a slice.
- **`ValueError: invalid literal for int()`**: there's something in the text that isn't a digit, like `KES 4500`.

## Check yourself

1. `"a,b,,c".split(",")`: how many things are in the list?
2. Why is it better to clean a number once, when it comes in, than each time you compare?
3. `clean_phone` returns `None` for a bad number. What must everyone who calls it do?

<details>
<summary>Answers</summary>

1. Four. Between the two commas there's an empty text, `""`.
2. You can't forget it in one place. Everything after the door may trust that the number is clean.
3. Check for `None` before using it. Otherwise a member with the phone number `None` ends up in the book.

</details>

## Sources

- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [Python documentation: `str.split`](https://docs.python.org/3/library/stdtypes.html#str.split)
- [Python documentation: `str.join`](https://docs.python.org/3/library/stdtypes.html#str.join)
