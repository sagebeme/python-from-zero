# Day 38: Borrowed Tools

## The brief

Yesterday's tools came with Python. Others are made by people all over the world, who give them away: for spreadsheets, charts, websites. From next week the course uses about fifteen of them.

Before you borrow a tool from a stranger, you look at the stranger. Today you learn how to install packages, where they go, and how to judge one. You can read and do the tasks without internet. Only the installing needs it.

## What you'll use

A **package** here is a bundle of modules that someone has published. Most are on **PyPI** (pypi.org), the Python Package Index. **`pip`** is the program that fetches and installs them.

### A room for each project

Suppose one program needs version 1 of a package and another needs version 2. If both use the computer's own Python, one of them breaks. So each project gets its own room, a **virtual environment**: a folder with its own Python and its own packages. **`venv`** makes one.

You've had one all along. In "Setting up", before Day 1, you made a folder called `.venv` in the course's folder. When you **activate** it, `python` means the Python in that room until you close the terminal. That's why `pytest` was there every day.

Make a second one now, to throw away. Open a **new** terminal in the course's folder, and don't activate `.venv`:

```bash
python -m venv scratch/trial
```

(On a Mac or Linux, type `python3` for this one line.) `python -m venv` means "run the module `venv`". Now walk in. On a Mac or Linux:

```bash
source scratch/trial/bin/activate
```

On Windows, in PowerShell:

```text
scratch\trial\Scripts\Activate.ps1
```

The line where you type now starts with `(trial)`. See what's in the room:

```bash
python -m pip list
```

Only `pip`. The room is empty. `python -m pip` is safer than `pip` alone, because it surely belongs to the Python you're using. Now fetch something:

```bash
python -m pip install requests==2.34.2
python -m pip list
```

You asked for one package and got several. `requests` needs others, its **dependencies**, and pip brings them along. To leave, type `deactivate`. To throw the room away, delete the folder `scratch/trial`. Nothing else on your computer has changed.

### Requirements files

A **requirements file** lists what a project needs, so that anyone can build the same room:

```text
# What the chama's program needs
requests==2.34.2
Jinja2==3.1.6      # for web pages
```

`==` **pins** the version: exactly this one. Without it, you get the newest, and a program that worked in January may break in June. In a version like `3.1.6`, a new first number usually means that old programs may need changes.

### Is it safe to borrow?

A package is somebody else's program, and it can do anything on your computer that you can. Before you install one, look at its page on PyPI:

- **The name, letter by letter.** Some people publish `requets` and hope that you mistype `requests`. That's called **typosquatting**. Copy the name from the project's own website.
- **The last release.** Nothing for five years? Then nobody mends its mistakes.
- **Who's behind it.** Is there a link to the source code, and are questions answered there?
- **The licence.** It says what you may do. MIT, BSD and Apache allow nearly everything. No licence means no permission.
- **Do you need it?** For ten lines of your own code, don't borrow.

### And uv?

You'll read about **`uv`**, a newer program that does the work of `venv` and `pip` in one, and much faster. `uv venv` makes a room, and `uv pip install -r requirements.txt` fills it. It also keeps a file with the exact version of every dependency. Many teams use it, and it's a good choice later. This course stays with `venv` and `pip`: they come with Python, and they're what the official Python Packaging User Guide teaches for installing packages.

## Predict first

```python
versions = ["3.1.9", "3.1.10", "3.1.2"]
print(max(versions))
print("10" > "9", 10 > 9)
```

<details>
<summary>What it prints</summary>

```output
3.1.9
False True
```

Text is compared letter by letter, and `1` comes before `9`. So `"3.1.10"` counts as smaller than `"3.1.9"`. For versions you must compare numbers.

</details>

## Steps

1. `where.py`, `describe(prefix, base_prefix)`: Python knows where it lives (`sys.prefix`) and which Python it was made from (`sys.base_prefix`). In a virtual environment they're different. Return the sentence from the docstring.
2. Make the throwaway environment as above. With `(trial)` active, run the line below. Then `deactivate`, activate your `.venv` again, and run it once more. Two rooms, two answers.

   ```bash
   python course.py run 38 where.py
   ```

3. `needs.py`: `clean_name`, then `read_requirements(filename)`. pip treats `Jinja2` and `jinja2`, or `_` and `-`, as the same name, so you need one spelling. Tuples (Day 21) are compared number by number, and that's what `version_key` is for.
4. `to_install(needs, installed)`: which lines are still to do?
5. Check your work. This needs your `.venv`, because `pytest` lives there:

   ```bash
   python course.py test 38
   ```

6. Now install what the rest of the course needs. It takes a few minutes and some hundred megabytes, so do it where the internet is cheap:

   ```bash
   python -m pip install -r requirements-later.txt
   python course.py check
   ```

## The kata: Almost the Right Name

In `kata.py`, `did_you_mean(name, known)` warns about names that look like a known one. `did_you_mean("requets", ["requests", "pandas"])` returns `"requests"`. For a name that's exactly right, or like none of them, it returns `None`.

The standard library has a tool: `get_close_matches(name, known, n=1, cutoff=0.8)` from `difflib` returns a list with the closest match, or an empty list. The `cutoff` says how alike they must be: 1 means equal.

## When you're stuck

- **`No module named pytest`, or `pytest is missing`**: you're in the wrong room. Activate `.venv`.
- **`error: externally-managed-environment`**: you're outside any room, and your system protects its own Python. Activate a virtual environment. Don't force it.
- **PowerShell says that running scripts is disabled**: use the older Command Prompt, and type `scratch\trial\Scripts\activate.bat`.
- **`The virtual environment was not created successfully because ensurepip is not available`**: on Ubuntu and Debian, install it once with `sudo apt install python3-venv`.
- **`ValueError: too many values to unpack`** (or `not enough values`): a line without `==`, or a comment with one, got through. Cut off the comment first, then look for `==`.

## Check yourself

1. You install `pandas` with `(trial)` active. Can a program in `.venv` use it?
2. Should the folder `.venv` go along when you send your project to a friend?
3. Why pin versions?

<details>
<summary>Answers</summary>

1. No. Each environment has its own packages.
2. No. It's big, and it works only on your computer. Send the requirements file, and your friend builds their own.
3. So that the program gets the same packages next year, and on every computer. You move to newer versions when you choose to, and test then.

</details>

## Sources

- [Python tutorial: virtual environments and packages](https://docs.python.org/3/tutorial/venv.html)
- [Python Packaging User Guide: installing packages with pip and venv](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/)
- [pip: requirements file format](https://pip.pypa.io/en/stable/reference/requirements-file-format/)
- [uv's documentation](https://docs.astral.sh/uv/)
