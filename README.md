# Python from Zero

A free 100-day course for complete beginners: from your first line of Python to a website with an AI assistant that shows where its answers come from. About an hour a day.

You don't need to know anything before Day 1. If you can open a file and type, you can start.

**Python** is a language for telling computers what to do. It's used for websites, for working with data, for small daily chores, and for most of today's AI.

## What you'll be able to do

- Write programs that read files, handle mistakes and don't lose data
- Prove that your code works, with tests that a machine runs for you
- Keep records in a database, fetch data from the internet, and turn it into charts and Excel files
- Build a website where people log in and see only what's theirs
- Use AI from your own code: get tidy data back, search by meaning, answer from your own documents, and check what it says
- Know when *not* to use AI

## The story

You help **Umoja**, a made-up savings group in Kisumu. A group like this is called a **chama**: friends who save together every month and lend to each other. Mama Atieno, the treasurer, keeps everything in a paper book. Njeri types, Kevin is late, Halima asks good questions, and Mzee Ouma asks "and what if?". You start with a program that greets them. It grows from there.

## The seven phases

| Phase | Days | It ends with |
|---|---|---|
| [1. First steps](phase-1-first-steps/README.md) | 1–13 | a calculator for the meeting day |
| [2. Functions and collections](phase-2-functions-and-collections/README.md) | 14–28 | the members' book |
| [3. Files, mistakes and tools](phase-3-files-mistakes-and-tools/README.md) | 29–42 | a file of M-Pesa messages turned into a report |
| [4. Code you can trust](phase-4-code-you-can-trust/README.md) | 43–54 | a loan book with a test for every rule |
| [5. Data and the internet](phase-5-data-and-the-internet/README.md) | 55–66 | the yearly report, with charts and a spreadsheet |
| [6. Put it on the web](phase-6-put-it-on-the-web/README.md) | 67–78 | the chama's own website |
| [7. Building with AI](phase-7-building-with-ai/README.md) | 79–100 | an assistant that answers from the chama's rules and records |

[SYLLABUS.md](SYLLABUS.md) lists all hundred days. A word you've forgotten is in [GLOSSARY.md](GLOSSARY.md).

## Does the AI part cost money?

No. The course brings a **practice AI**: a small program that answers like an AI service, with prepared answers. Every lesson and every test works with it, without a key and without the internet. When you want real answers, there are three ways:

| Way | Cost | Good to know |
|---|---|---|
| **Ollama**: a small AI model on your own laptop | Free | Nothing you type leaves your computer. About 3.5 GB to download on Windows or Linux |
| **Google Gemini's free tier** | Free, within limits | For people of 18 and over. Google may use what you send, and people may read it, so only made-up data |
| **OpenAI**, or another paid service | OpenAI starts at $5, paid in advance | Never needed |

You choose on Day 81. Changing your mind means changing three lines in a settings file.

## Setting up

You need a laptop with Windows, a Mac or Linux, and about 1 GB of free space (about 6 GB if you add Ollama on Day 81). Follow the part for your own system, then go on to [Everyone](#everyone).

A **terminal** is a window where you type commands instead of clicking. You'll use two or three commands a day.

### If you use Windows

You need Windows 10 or 11.

1. Go to [python.org/downloads](https://www.python.org/downloads/) and get the **Python install manager**. It's also in the Microsoft Store, and that one is the same. Run it.
2. Click Start, type `Terminal` (or `PowerShell` on Windows 10), and open it. Install Python and look at the version. It should be 3.12 or higher:

   ```powershell
   py install 3.14
   py --version
   ```

3. Install an editor, the program you write code in. [Visual Studio Code](https://code.visualstudio.com/) is free. When it offers its Python extension, say yes.

### If you use a Mac

1. Go to [python.org/downloads](https://www.python.org/downloads/), get the installer for macOS, and run it.
2. Open **Terminal** (`Cmd`+`Space`, then type `Terminal`). Look at the version. It should be 3.12 or higher:

   ```bash
   python3 --version
   ```

3. Install an editor, the program you write code in. [Visual Studio Code](https://code.visualstudio.com/) is free. When it offers its Python extension, say yes.

### If you use Linux

Python is there already. On Ubuntu, Linux Mint and Debian one small part is missing. Open a terminal (`Ctrl`+`Alt`+`T`) and type:

```bash
sudo apt update
sudo apt install python3-venv
python3 --version
```

`sudo` means "do this as the administrator". It asks for your password and shows nothing while you type it.

You need 3.12 or higher: Ubuntu 24.04, Linux Mint 22 or Debian 13, or anything newer. As an editor, [Visual Studio Code](https://code.visualstudio.com/) is free. The text editor you have works too.

### Everyone

**1. Get the course.** On the course's page on GitHub, click **Code**, then **Download ZIP**, and unpack it somewhere you'll find it again, such as your Documents. If you know Git: `git clone` works too.

**2. Open the folder** in your editor (File, Open Folder), and open a terminal in it. In Visual Studio Code that's Terminal, New Terminal.

**3. Make a private place for the course's packages.** It's a folder named `.venv` inside the course's folder, and it keeps the course apart from everything else on your computer. Day 38 explains it. For now, type the lines for your system.

Windows:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Mac and Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The start of the line now shows `(.venv)`.

**4. Check it.** It should say `fine` twice. The other two lines are for later:

```bash
python course.py check
```

Now open [Day 1](phase-1-first-steps/day-001-say-hello/README.md).

**Each time you come back:** open the folder, open a terminal, and switch the private place on again. On Windows `.venv\Scripts\Activate.ps1`, on a Mac or Linux `source .venv/bin/activate`. If the line starts with `(.venv)`, it's on.

## How a day works

```text
phase-2-functions-and-collections/day-019-one-list-two-names/
├── README.md      the lesson
├── starter/       your files, with gaps
├── solution/      one way to do it, for when you've really tried
└── test_day.py    the tests
```

1. Read the lesson. At **Predict first**, say what the code will print before you look. A wrong guess teaches you more than a right one.
2. Fill in the files in `starter/`. Run them as often as you like: `python course.py run 19 lists.py`
3. Check your work: `python course.py test 19`. It says what's missing.
4. Do the **kata**, a small puzzle to finish with.
5. Answer the questions at **Check yourself**, out loud.

Look into `solution/` only after you've tried. Read it, close it, and write your own version from memory. That works far better than copying.

Thinking of asking ChatGPT, Claude or another AI tool for help? Read [WORKING-WITH-AI.md](WORKING-WITH-AI.md) first: how to use one as a tutor, which are free, and what never to paste.

An hour a day is a plan, not a rule. Some days take twenty minutes and some take three evenings. If you miss a week, start again two days before the place where you stopped.

## If something doesn't work

- **`python: command not found`** or **`Python was not found`**: your `.venv` isn't on. See [Everyone](#everyone), "Each time you come back".
- **`running scripts is disabled on this system`** (Windows): Windows blocks small scripts until you allow your own. Type `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, answer `Y`, and try again. It's [what the Python documentation advises](https://docs.python.org/3/library/venv.html#how-venvs-work).
- **`ensurepip is not available`** (Ubuntu, Debian): `sudo apt install python3-venv`, then make the `.venv` again.
- **`pytest is missing`**: the `.venv` is on, but step 3's last line hasn't been done yet.
- **`can't open file 'course.py'`**: your terminal is in another folder. Open it from inside the editor.
- **Is it me, or the course?** `python course.py test 19 --solution` checks our answer. If that fails too, it's not you.

## The website

The same lessons, with a page for each day and a list of what you've done:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Then open <http://localhost:8000/site/>. Your progress stays in your browser.

## Removing it

Everything is in one folder. Delete it, and it's gone, your answers too. Python itself, your editor and Ollama are removed like any other program.

## Checking the course itself

```bash
pip install -r tools/requirements.txt
python tools/verify.py
```

This proves for every day that the solutions pass, that the empty starters fail, and that the examples in the lessons print what the lessons say. `python tools/sitedata.py` writes the website's data and [SOURCES.md](SOURCES.md) again after a change. [CODING-RULES.md](CODING-RULES.md) says how code is written here.

## Licence and thanks

The text and the code are free to use, change and share, if you say where they're from: [CC BY 4.0](LICENSE). Where the facts come from is in [SOURCES.md](SOURCES.md).

Umoja and its members are made up. So are all phone numbers, payments and passwords in the lessons.
