"""Day 39: Save Points.

Your Git commands run in a new repository in a temporary folder, with settings of its own. Your own repositories and
your own Git settings are never touched.
"""

import os
import shlex
import shutil
import subprocess

import pytest

ALLOWED = {"init", "add", "commit", "status", "diff", "log", "show", "restore", "revert"}
MEMBERS = "Halima\nKevin\nNjeri\n"


class Repository:
    """A folder for trying Git commands, cut off from everything else on the computer."""

    def __init__(self, folder):
        self.path = folder / "umoja"
        self.path.mkdir()
        config = folder / "gitconfig"
        config.write_text(
            "[user]\n\tname = A Learner\n\temail = learner@example.com\n[init]\n\tdefaultBranch = main\n"
            "[core]\n\tautocrlf = false\n[commit]\n\tgpgsign = false\n",
            encoding="utf-8",
        )
        self.env = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
        self.env |= {
            "HOME": str(folder),
            "XDG_CONFIG_HOME": str(folder),
            "GIT_CONFIG_GLOBAL": str(config),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CEILING_DIRECTORIES": str(folder),
            "GIT_EDITOR": "true",
            "GIT_PAGER": "cat",
            "GIT_TERMINAL_PROMPT": "0",
        }

    def git(self, *args):
        """Run one git command here."""
        return subprocess.run(
            ["git", *args], cwd=self.path, env=self.env, capture_output=True, text=True, encoding="utf-8",
            stdin=subprocess.DEVNULL, timeout=20,
        )  # fmt: skip

    def write(self, name, text):
        (self.path / name).write_text(text, encoding="utf-8", newline="\n")

    def read(self, name):
        return (self.path / name).read_text(encoding="utf-8")

    def save(self, message):
        """Commit everything, as the start of a test."""
        for args in (["add", "."], ["commit", "-m", message]):
            done = self.git(*args)
            assert done.returncode == 0, done.stderr

    def subjects(self):
        """The first lines of all commit messages, the newest first."""
        return self.git("log", "--format=%s").stdout.splitlines()

    def follow(self, file):
        """Run the learner's commands from a text file."""
        for line in file.read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            words = shlex.split(line)
            assert words[0] == "git", f"every command starts with git: {line}"
            assert len(words) > 1 and words[1] in ALLOWED, f"this isn't a command from today's lesson: {line}"
            assert words[1] != "init" or len(words) == 2, "write git init with nothing after it"
            done = self.git(*words[1:])
            assert done.returncode == 0, f"{line}\nGit says: {done.stderr or done.stdout}"


@pytest.fixture
def repo(tmp_path):
    if not shutil.which("git"):
        pytest.skip("Git isn't installed, so this can't be checked. See 'Getting Git' in the lesson")
    folder = tmp_path / "for_git"
    folder.mkdir()
    return Repository(folder)


def test_gitignore(repo, work):
    repo.git("init")
    repo.write(".gitignore", (work / "gitignore.txt").read_text(encoding="utf-8"))

    def ignored(name):
        return repo.git("check-ignore", "-q", name).returncode == 0

    for name in (".env", ".venv/pyvenv.cfg", "__pycache__/book.pyc", "umoja/__pycache__/money.pyc", "umoja.db"):
        assert ignored(name), f"{name} should be left alone by Git"
    for name in ("members.txt", "book.py", ".env.example", ".gitignore"):
        assert not ignored(name), f"{name} should be saved, but your patterns leave it out"


def test_first_save(repo, work):
    repo.write("members.txt", MEMBERS)
    repo.write(".env", "PASSWORD=made-up\n")
    repo.write(".gitignore", ".env\n")
    repo.follow(work / "first_save.txt")
    assert len(repo.subjects()) == 1, "there should be exactly one commit"
    assert len(repo.subjects()[0]) >= 8, "say in the message what you saved"
    saved = set(repo.git("ls-files").stdout.split())
    assert saved == {"members.txt", ".gitignore"}, "the commit should hold members.txt and .gitignore"


def test_throw_away(repo, work):
    repo.git("init")
    repo.write("members.txt", MEMBERS)
    repo.save("Add the list of members")
    repo.write("members.txt", "Oh no\n")
    repo.follow(work / "throw_away.txt")
    assert repo.read("members.txt") == MEMBERS, "members.txt is still the spoiled one"
    assert len(repo.subjects()) == 1, "this needs no new commit"


def test_undo(repo, work):
    repo.git("init")
    repo.write("members.txt", MEMBERS)
    repo.save("Add the list of members")
    repo.write("members.txt", "Halima\nNjeri\n")
    repo.save("Remove Kevin")
    repo.follow(work / "undo.txt")
    assert repo.read("members.txt") == MEMBERS, "Kevin isn't back in members.txt"
    assert len(repo.subjects()) == 3, "undo it with a new commit, and keep the two old ones"
    assert repo.subjects()[1:] == ["Remove Kevin", "Add the list of members"]
    assert repo.git("status", "--porcelain").stdout == "", "something isn't committed yet"


def test_read_log(load):
    read_log = load("history.py").read_log
    text = "a1b2c3d|2027-01-09|Add Musa\n9f8e7d6|2026-12-12|Show savings | loans\n"
    assert read_log(text) == [
        {"id": "a1b2c3d", "date": "2027-01-09", "subject": "Add Musa"},
        {"id": "9f8e7d6", "date": "2026-12-12", "subject": "Show savings | loans"},
    ]
    assert read_log("") == []


def test_commits_per_day(load):
    commits_per_day = load("history.py").commits_per_day
    commits = [{"date": "2027-01-09"}, {"date": "2027-01-09"}, {"date": "2026-12-12"}]
    assert commits_per_day(commits) == {"2027-01-09": 2, "2026-12-12": 1}


def test_kata_a_message_for_later(load):
    message_problem = load("kata.py").message_problem
    assert message_problem("   ") == "empty"
    assert message_problem("x" * 51) == "too long"
    assert message_problem("x" * 50) is None
    assert message_problem("Update.") == "says nothing"
    assert message_problem("WIP") == "says nothing"
    assert message_problem("Fix the total when a fine is missing") is None
