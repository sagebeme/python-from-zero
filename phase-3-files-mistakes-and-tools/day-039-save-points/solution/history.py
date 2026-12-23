"""Read the history of a repository."""

import subprocess


def read_log(text):
    """Return a list with a dictionary for each commit: its id, date and subject.

    Each line of `text` looks like "a1b2c3d|2027-01-09|Add Musa". A subject may have a | in it too.
    """
    commits = []
    for line in text.splitlines():
        commit_id, day, subject = line.split("|", 2)
        commits.append({"id": commit_id, "date": day, "subject": subject})
    return commits


def commits_per_day(commits):
    """Return a dictionary: each date, and how many commits it has."""
    counts = {}
    for commit in commits:
        counts[commit["date"]] = counts.get(commit["date"], 0) + 1
    return counts


def ask_git():
    """Run git log in the current folder, and return what it prints. subprocess.run starts another program."""
    command = ["git", "log", "--format=%h|%as|%s"]
    return subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=True).stdout


def main():
    """Print the days on which something was committed."""
    for day, count in commits_per_day(read_log(ask_git())).items():
        print(f"{day}: {count}")


if __name__ == "__main__":
    main()
