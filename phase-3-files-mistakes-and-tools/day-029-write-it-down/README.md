# Day 29: Write It Down

## The brief

Njeri takes the minutes of every meeting: who said what, and what was decided. Last month she typed them into your members' book from Day 28, closed the window, and they were gone. Everything a program knows disappears when the program ends.

A file stays. Today your programs learn to write things down and to read them again tomorrow.

## What you'll use

**`open`** opens a file and gives you something to read from or write to. `minutes.txt` is in your folder:

```python
with open("minutes.txt", encoding="utf-8") as file:
    text = file.read()

print(len(text.splitlines()), "lines")
```

```output
7 lines
```

- **`with ... as file:`** gives the opened file the name `file`, and **closes** it when the indented part ends, even if something goes wrong inside. An unclosed file can lose its last lines.
- **`file.read()`** gives everything as one text. `splitlines()` cuts a text into a list of lines.
- **`encoding="utf-8"`** is explained below. Write it every time.

You can also loop over a file, one line at a time:

```python
with open("minutes.txt", encoding="utf-8") as file:
    for line in file:
        if line.startswith("Halima"):
            print(line.rstrip("\n"))
```

```output
Halima: can I borrow for a sewing machine?
Halima: then I sew school uniforms until I can.
```

Each line still has its line end, a hidden character written `\n`. `print` adds another one, so you'd see empty lines in between. `rstrip("\n")` takes it off.

### Writing

The second thing you give to `open` is the **mode**: what you want to do.

| Mode | What it does |
|---|---|
| `"r"` | read. This is what you get if you leave it out. The file must exist |
| `"w"` | write. Makes the file. **If it exists, it's emptied first** |
| `"a"` | append: add at the end. Makes the file if there's none |

```python
with open("list.txt", "w", encoding="utf-8") as file:
    file.write("Halima\n")
    file.write("Kevin\n")

with open("list.txt", "a", encoding="utf-8") as file:
    file.write("Njeri\n")

with open("list.txt", encoding="utf-8") as file:
    print(file.read())
```

```output
Halima
Kevin
Njeri
```

`write` doesn't add a line end. You write the `\n` yourself.

### What is an encoding?

A file holds only numbers. An **encoding** is the table that says which numbers stand for which letter. If you write with one table and read with another, you get this:

```python
word = "café"
numbers = word.encode("utf-8")
print(numbers.decode("latin-1"))
```

```output
cafÃ©
```

You've seen that kind of rubbish in emails. **UTF-8** is the table almost everybody uses now, and it has every letter of every language. On Windows, Python before version 3.15 may choose an older table if you don't say anything. So say it: `encoding="utf-8"`, for reading and for writing.

## Predict first

```python
with open("box.txt", "w", encoding="utf-8") as file:
    file.write("500")
    file.write("700\n")

with open("box.txt", "w", encoding="utf-8") as file:
    file.write("100\n")

with open("box.txt", encoding="utf-8") as file:
    print(file.read())
```

<details>
<summary>What it prints</summary>

```output
100
```

The second `open` with `"w"` emptied the file before writing. The first part had made one line, `500700`, because there was no `\n` between the two. That line is gone too.

</details>

## Steps

1. `fix_me.py`: Njeri's program should end with three points in the file. Run it, see what's missing, and change **one line**.
2. `notes.py`, `save_lines(filename, lines)`: write each text of the list on its own line. An old file with that name is replaced.
3. `notes.py`, `read_lines(filename)`: return a list of the lines, without their line ends. Keep empty lines and spaces.
4. `notes.py`, `add_line(filename, line)`: add one line at the end. Everything else stays.
5. Check your work:

   ```bash
   python course.py test 29
   ```

To try a function yourself, write a few lines under it, such as `print(read_lines("minutes.txt"))`, and run `python course.py run 29 notes.py`. Take them out again afterwards.

## The kata: Who Said Most?

In `kata.py`, `count_speakers(filename)` reads minutes and returns a dictionary with each speaker and how many lines they have. A speaker's line has `: ` in it, and the name is what comes before the first one. Other lines, like the title, don't count.

For `minutes.txt`, Halima has 2 and the four others have 1.

## When you're stuck

- **`FileNotFoundError: [Errno 2] No such file or directory`**: the name is misspelled, or the file is in another folder. Tomorrow is about folders.
- **My file is empty**: you opened it with `"w"`. That empties it at once, even if you write nothing. To read, leave the mode out.
- **There are empty lines between my lines when I print**: the line has its own `\n`, and `print` adds another. Use `rstrip("\n")`.
- **`ValueError: I/O operation on closed file.`**: you used `file` after the indented part. Read inside the `with`, and use the result after it.
- **`TypeError: write() argument must be str, not int`**: `write` takes only text. Use `str(500)` or an f-string.

## Check yourself

1. You open a file with `"w"` and the program crashes before the first `write`. What's in the file?
2. Why `with`, when `file = open(...)` also works?
3. Your file shows `cafÃ©`. Is the file broken?

<details>
<summary>Answers</summary>

1. Nothing. The old text was removed when the file was opened. Day 32 shows a safer way.
2. `with` closes the file for you, whatever happens. Without it you have to remember `file.close()`, also when there's an error.
3. Probably not. It was written as UTF-8 and read with another table. Read it again with the right encoding.

</details>

## Sources

- [Python tutorial: reading and writing files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Python documentation: `open`](https://docs.python.org/3/library/functions.html#open)
- [Python documentation: Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)
