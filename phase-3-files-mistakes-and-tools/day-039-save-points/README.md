# Day 39: Save Points

## The brief

In a friend's folder you find `book.py`, `book_new.py`, `book_new2.py` and `book_REALLY_final.py`. Which one works? Nobody knows, not even the friend.

**Git** ends that. It keeps every version you save, with a note about why. You can look back, compare, and return to yesterday. Nearly every programmer uses it.

## What you'll use

### Getting Git

Type `git --version`. If a number comes back, you have it. If not, get it from [git-scm.com](https://git-scm.com/downloads) (Windows: keep all the suggested answers), and open a new terminal.

Tell it once who you are. Your name and email are written into everything you save, and if you publish your work one day, everybody can read them:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

### Three places

A folder that Git looks after is a **repository**. A saved version is a **commit**. A change goes through three places:

```text
your files   -- git add -->   the waiting area   -- git commit -->   the history
```

Why the waiting area? You may have changed five files, and only two belong together. You `add` those two, and commit them with one message.

Try it. Make a new folder `umoja-notes` somewhere **outside** the course's folder, go into it with `cd`, and put a file `members.txt` in it with a few names. Then:

```bash
git init
git status
git add members.txt
git commit -m "Add the list of members"
```

`git init` makes the folder a repository. `git status` says what's changed and what's waiting. Type it often. It changes nothing. The text after `-m` is the message. On Windows use double quotes.

Now add Musa at the end of the file and look:

```bash
git diff
```

```text
 Halima
 Kevin
+Musa
```

(There are a few lines above these about the file. You can skip them.) `git diff` shows what's different from what you last added: `+` for new lines, `-` for lines that are gone. Add and commit again, then:

```bash
git log --oneline
```

```text
4e1f0c2 Add Musa
a83bd57 Add the list of members
```

Each commit has an **id**, the strange word in front (yours will be different). The newest is on top, and its other name is **`HEAD`**.

### Going back

| What happened | What to type |
|---|---|
| I spoiled a file, and haven't added or committed it | `git restore members.txt` |
| I added a file and didn't want to yet | `git restore --staged members.txt` |
| My last commit was a mistake | `git revert --no-edit HEAD` |
| I want to see what a commit changed | `git show a83bd57` |

**`restore`** throws your changes to that file away. They were never saved, so they can't come back. **`revert`** makes a **new** commit that does the opposite of the old one. The mistake stays in the history, and so does the repair. (`--no-edit` takes Git's own message, so that no editor opens.)

### What Git should leave alone

A file called **`.gitignore`** lists names that Git must not save, one on each line. `*.db` means every name that ends in `.db`, and a `/` at the end means a folder. Leave out what can be made again (`__pycache__/`, `.venv/`), and above all anything secret. A password in the history stays there, even if you delete the file in the next commit.

## Predict first

You change `members.txt`, type `git add members.txt`, and then change it **again**. Then you type `git commit -m "Add Musa"`. Which version is saved?

<details>
<summary>What's saved</summary>

The first one, as it was when you typed `git add`. The waiting area holds a copy from that moment. Your second change is still in the file, but not in the commit. `git status` shows it.

</details>

## Steps

In the three command files, write one command on each line. The test makes a new repository in a temporary folder and runs them there. It never touches your own repositories.

1. Do the example above by hand first. An hour with Git in your fingers is worth more than any text.
2. `gitignore.txt`: patterns for `.env` (secrets), `.venv/`, `__pycache__/` and all files that end in `.db`. In a real project this file would be called `.gitignore`. Here it has another name, so that it doesn't change what Git does with the course.
3. `first_save.txt`: the folder has `members.txt`, `.gitignore` and a secret `.env`. Make a repository, and save the first two in one commit.
4. `throw_away.txt`: `members.txt` was spoiled and not committed. Bring back the saved one.
5. `undo.txt`: the newest commit removed Kevin by mistake. Undo it with a new commit.
6. `history.py`: `git log` can print lines like `a1b2c3d|2027-01-09|Add Musa`. Write `read_log(text)`, which turns them into dictionaries, and `commits_per_day(commits)`.
7. Check your work:

   ```bash
   python course.py test 39
   ```

To use `history.py` on your own repository, copy it into `umoja-notes` and type `python history.py` there.

## The kata: A Message for Later

In a year, "update" tells you nothing. A good message says what the change does: "Add Musa", "Round fines down". In `kata.py`, `message_problem(subject)` returns `"empty"`, `"too long"` (more than 50 characters), `"says nothing"` (one of the words in `LAZY`), or `None` if it's fine.

## When you're stuck

- **The test says `4 skipped`**: Git isn't installed, or this terminal was open before you installed it. See "Getting Git" above.
- **`fatal: not a git repository`**: you're in the wrong folder, or `git init` is missing.
- **`Author identity unknown`**: do the two `git config` lines above.
- **`nothing added to commit but untracked files present`**: `git add` first.
- **A strange editor opened**: you forgot `-m`. If it's Vim, type `:q!` and press Enter to leave.
- **Git still saves a file that's in `.gitignore`**: it was committed before. `git rm --cached name` makes Git forget it and leaves the file on your disk.
- **`ValueError: too many values to unpack`** in `read_log`: a subject has a `|` in it. `split("|", 2)` cuts at most twice.

## Check yourself

1. What's the difference between `git restore` and `git revert`?
2. You committed a password and deleted it in the next commit. Is it safe?
3. Is Git a backup?

<details>
<summary>Answers</summary>

1. `restore` throws away changes that aren't committed. `revert` undoes a commit with a new commit.
2. No. It's still in the history. Change the password.
3. Not alone. The history is in the same folder, in a hidden `.git`. If the laptop is lost, so is the history. A copy on another computer or a site like GitHub makes it one.

</details>

## Sources

- [Pro Git, the free book: recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository)
- [Git documentation: `git restore`](https://git-scm.com/docs/git-restore)
- [Git documentation: `gitignore`](https://git-scm.com/docs/gitignore)
