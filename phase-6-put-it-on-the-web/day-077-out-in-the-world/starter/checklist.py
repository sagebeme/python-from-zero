"""Is this website ready to go out? python course.py run 77 checklist.py"""

import os
import sys
from collections.abc import Mapping
from pathlib import Path


def lines_of(path: Path) -> list[str]:
    """The lines of a file, without empty ones and comments. A file that isn't there has none."""


def find_problems(folder: Path, env: Mapping[str, str]) -> list[str]:
    """Everything that must be mended before the website in `folder` goes out with the settings `env`.

    In this order, and exactly these sentences:
        requirements.txt is missing or empty.
        requirements.txt: fastapi has no fixed version.        for each line without ==
        .gitignore doesn't mention .env.                       the same for *.db
        UMOJA_SECRET_KEY is missing or too short.              32 letters or more
        UMOJA_HTTPS isn't yes.
        UMOJA_DATABASE isn't a full path.                      Path(...).is_absolute()
    An empty list means: ready.
    """


def main() -> int:
    """Print the problems. The exit code is 1 when there are any, so that another program can stop (Day 40)."""
    problems = find_problems(Path("."), os.environ)
    for problem in problems:
        print(f"[ ] {problem}")
    print("Not ready yet." if problems else "Ready.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
