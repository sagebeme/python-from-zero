# Day 40: Commands with Options

## The brief

To work out Kevin's fine, Njeri opens your program, looks for the line with his name, changes a number and saves. Once she changed the wrong line.

A good tool doesn't have to be opened. You tell it what you want when you start it, as you've done all along with `python course.py test 40`. Today your programs learn to listen.

## What you'll use

The words after the program's name are its **arguments**. **`argparse`** reads them, checks them and explains them:

```python
import argparse

parser = argparse.ArgumentParser(description="Work out a loan.")
parser.add_argument("amount", type=int, help="how much is borrowed")
parser.add_argument("--months", type=int, default=3, help="how long")
parser.add_argument("--quiet", action="store_true", help="only the number")

args = parser.parse_args(["9000", "--months", "2"])
print(args.amount, args.months, args.quiet)
```

```output
9000 2 False
```

In a real program you write `parser.parse_args()` with nothing between the brackets. Then it takes the words from the command line. The list here only shows what would be typed: `loan.py 9000 --months 2`.

- **`amount`** has no dashes. It must be there, and its place matters.
- **`--months`** has two dashes. It's an **option**: it may be left out, and then it's the `default`.
- **`type=int`** turns the text into a number, and refuses what isn't one.
- **`action="store_true"`** makes a switch: `True` when it's there, `False` when it isn't.
- **`choices=["sw", "en"]`** allows only these.

You get two things as a gift. `--help` shows how the program is used, from your `help` texts. And a wrong command gets a clear answer:

```text
usage: loan.py [-h] [--months MONTHS] [--quiet] amount
loan.py: error: argument amount: invalid int value: 'much'
```

If you find a problem that `argparse` can't know about, `parser.error("...")` prints the same kind of message and ends the program.

### Two ways out

A program has two outputs. Both show on the screen, but they can be sent to different places:

- **Standard output**: the result. `print` writes there.
- **Standard error**: messages about problems. `print("...", file=sys.stderr)` writes there.

Somebody may save your result in a file, with `>`. A warning in the middle would spoil it. On standard error it still reaches the screen:

```bash
python course.py run 40 check.py payments.txt > total.txt
```

### Did it go well?

When a program ends, it leaves a number behind for whoever started it: the **exit code**. **0 means all went well**, and anything else means trouble. `argparse` uses 2 for a wrong command. We use 1 for other problems. **`sys.exit(code)`** ends the program with a code:

```python
import sys


def main():
    print("The file is missing", file=sys.stderr)
    return 1


code = main()
print("The program would end with", code)
```

```output
The program would end with 1
```

A program ends with `sys.exit(main())` under `if __name__ == "__main__":` (Day 35). To see the code of the last command, type `echo $?` on a Mac or Linux, or `$LASTEXITCODE` in PowerShell. Other programs look at it too. That's how `course.py` and the tests know whether something failed.

## Predict first

```python
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("name")
parser.add_argument("--times", default=2)
args = parser.parse_args(["Karibu ", "--times", "3"])
print(args.name * 2)
print(args.times * 2)
```

<details>
<summary>What it prints</summary>

```output
Karibu Karibu
33
```

There's no `type=int` at `--times`, so the `3` is text, and text times two is `33`. Everything on a command line is text until you say otherwise.

</details>

## Steps

1. `fine.py`: 50 shillings for each time late, 100 for each time absent. `fine.py Kevin --late 2 --absent 1` prints `Kevin owes KES 200`. An unknown name gives a message on standard error and exit code 1. A number below 0 is a wrong command: use `parser.error`.
2. `check.py`: read a file of amounts, one on each line. Print `Total: KES 1,700`, or only `1700` with `--quiet`. Bad lines (no whole number, or below 1) go to standard error with their line number, and the exit code becomes 1. Use `enumerate(file, start=1)` for the numbers.
3. Try them, also with `--help`, a wrong name and a word instead of a number:

   ```bash
   python course.py run 40 fine.py Kevin --late 2
   python course.py run 40 check.py payments.txt
   ```

4. Check your work:

   ```bash
   python course.py test 40
   ```

## The kata: Two Languages

`kata.py Halima` prints `Karibu, Halima!`, and `kata.py Halima --language en` prints `Welcome, Halima!`. Only `sw` and `en` are allowed, and `sw` is used when nothing is said.

## When you're stuck

- **`error: the following arguments are required: name`**: an argument without dashes must be typed. The program works, the command was incomplete.
- **`AttributeError: 'Namespace' object has no attribute`**: the name after `args.` is the option's name without the dashes. A dash inside becomes `_`: `--due-date` is `args.due_date`.
- **The test says exit code 0 instead of 1**: `return 1` alone isn't enough. The last line must be `sys.exit(main())`.
- **A traceback for a missing file**: catch `FileNotFoundError` (Day 33), and print a sentence for the user.

## Check yourself

1. When should something be an option, and when a plain argument?
2. Why not print error messages with a normal `print`?
3. Which exit code does a program have that crashes with a traceback?

<details>
<summary>Answers</summary>

1. If the program makes no sense without it, a plain argument. If there's a sensible default, an option.
2. Someone may save the output in a file or give it to another program. The message would land in the middle of the data, and nobody would see it.
3. 1. Python sets that itself.

</details>

## Sources

- [Python documentation: argparse tutorial](https://docs.python.org/3/howto/argparse.html)
- [Python documentation: `argparse`](https://docs.python.org/3/library/argparse.html)
- [Python documentation: `sys.exit`](https://docs.python.org/3/library/sys.html#sys.exit)
