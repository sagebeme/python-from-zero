# Day 3: Words and Sentences

## The brief

Njeri, the secretary, sends twelve invitations before each meeting. They're all the same except for the name. Last month she copied one, forgot to change the name, and Baraka got a letter that began "Dear Zawadi".

Today you write the sentence once and leave a gap for the name. Python fills the gap.

## What you'll use

### Text is a value too

A piece of text is called a **string**: a string of letters, one after the other. It can have a name, as numbers did on Day 2.

```python
name = "Halima"
print("Karibu", name)
```

```output
Karibu Halima
```

You may use `"` or `'` around a string, as long as both ends are the same. That's useful when there's one inside the text:

```python
print("Mama Atieno's house")
print('She said "Karibu" to everybody.')
```

```output
Mama Atieno's house
She said "Karibu" to everybody.
```

### Things you can do with a string

Try these at the interactive prompt (Day 2). It shows strings with quotes, to tell you that they're text.

```pycon
>>> name = "Halima"
>>> len(name)
6
>>> name.upper()
'HALIMA'
>>> name.lower()
'halima'
>>> "=" * 10
'=========='
>>> name + " Yusuf"
'Halima Yusuf'
```

- **`len`** is short for length. It counts the characters: letters, spaces and signs.
- **`upper`** and **`lower`** give the text in capitals or in small letters. They're written after a dot, with `()` at the end. A tool that belongs to a value like this is called a **method**.
- `*` repeats a string, and `+` puts two together. `+` adds no space. You have to write it yourself.

### A string never changes

`upper` doesn't change the old text. It gives you a **new** one, and you have to put a name on it:

```python
name = "Kevin"
name.upper()
print(name)
name = name.upper()
print(name)
```

```output
Kevin
KEVIN
```

| Line | `name` after it | Shown |
|---|---|---|
| 1: `name = "Kevin"` | Kevin | |
| 2: `name.upper()` | Kevin (the new text was thrown away) | |
| 3: `print(name)` | Kevin | Kevin |
| 4: `name = name.upper()` | KEVIN | |
| 5: `print(name)` | KEVIN | KEVIN |

It's the same as `box + 50` yesterday: without `=`, nobody keeps the answer.

### Sentences with gaps

Put an `f` in front of the first quote, and every `{ }` becomes a gap. Python puts the value in it. This is called an **f-string** (the f is for "formatted").

```python
name = "Kevin"
fine = 50
print(f"{name} pays {fine} shillings.")
print(f"{name.upper()} has {len(name)} letters.")
```

```output
Kevin pays 50 shillings.
KEVIN has 5 letters.
```

It takes text and numbers, and you can even work something out inside the gap. From today on, we'll use this for almost everything we print.

## Predict first

```python
name = "Musa"
badge = name + "!"
name = "Kiptoo"
print(f"{badge} {len(badge)}")
print("{name}")
```

<details>
<summary>What it prints</summary>

```output
Musa! 5
{name}
```

`badge` was made on line 2, from what `name` held then. Moving `name` to Kiptoo doesn't change it (Day 2). It has 5 characters, because `!` counts.

The last line has no `f` in front. So it's ordinary text, and the curly brackets are shown as they are.

</details>

## Steps

1. `invitation.py`: three names are there. Print these two lines with f-strings:

   ```text
   Dear Halima,
   the next meeting is on 9 January 2027 at Mama Atieno's house.
   ```

   Then change `name` to `"Baraka"` and run it again.
2. `heading.py`: print the `title` in capitals, and under it a line of `=` signs that's exactly as long. Don't count by hand. Let `len` do it, so that it's right for every title.

   ```text
   UMOJA SAVINGS GROUP
   ===================
   ```

3. `fix_me.py`: it should print `KEVIN, please pay 50 shillings.` There are two mistakes, and Python doesn't complain about either of them. Trace it.
4. Check your work:

   ```bash
   python course.py run 3 invitation.py
   python course.py test 3
   ```

## The kata: A Badge for Anybody

On Day 1 you made a badge for one person and counted the signs yourself. In `kata.py`, make a badge that fits any `name`. There's one space on each side of the name, and the line above and below fits exactly:

```text
+-------------+
| MAMA ATIENO |
+-------------+
```

How many `-` signs are there, compared with the length of the name?

## When you're stuck

- **`{name}` is shown with its brackets**: the `f` in front of the first quote is missing.
- **`SyntaxError: unterminated string literal`**: a quote is missing, or there's a `'` inside a text that began with `'`. Use `"` on the outside.
- **`TypeError: can only concatenate str (not "int") to str`**: you used `+` between text and a number. Use an f-string.
- **It prints something like `<built-in method upper of str object ...>`**: you wrote `name.upper` without `()`. The brackets make it happen.
- **The words are stuck together**: `+` adds no space. Write one inside the quotes.

## Check yourself

1. How long is `"Mama Atieno"`, according to `len`?
2. What's the difference between `"500"` and `500`?
3. After `name = "Zawadi"` and `loud = name.upper()`, what do `name` and `loud` hold?

<details>
<summary>Answers</summary>

1. 11. The space counts as a character.
2. `"500"` is text, made of three characters. `500` is a number you can calculate with. `"500" * 2` gives `"500500"`, and `500 * 2` gives `1000`.
3. `name` still holds `Zawadi`. `loud` holds `ZAWADI`. The method made a new string.

</details>

## Sources

- [Python tutorial: text](https://docs.python.org/3/tutorial/introduction.html#text)
- [Python tutorial: formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
- [Python documentation: string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
