"""Is this website ready to go out? python course.py run 77 checklist.py"""

import os
import sys
from collections.abc import Mapping
from pathlib import Path


def lines_of(path: Path) -> list[str]:
    """The lines of a file, without empty ones and comments. A file that isn't there has none."""
    if not path.is_file():
        return []
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    return [line for line in lines if line and not line.startswith("#")]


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
    problems = []
    packages = lines_of(folder / "requirements.txt")
    if not packages:
        problems.append("requirements.txt is missing or empty.")
    problems += [f"requirements.txt: {line} has no fixed version." for line in packages if "==" not in line]
    ignored = lines_of(folder / ".gitignore")
    problems += [f".gitignore doesn't mention {name}." for name in (".env", "*.db") if name not in ignored]
    if len(env.get("UMOJA_SECRET_KEY", "")) < 32:
        problems.append("UMOJA_SECRET_KEY is missing or too short.")
    if env.get("UMOJA_HTTPS") != "yes":
        problems.append("UMOJA_HTTPS isn't yes.")
    if not Path(env.get("UMOJA_DATABASE", "")).is_absolute():
        problems.append("UMOJA_DATABASE isn't a full path.")
    return problems


def main() -> int:
    """Print the problems. The exit code is 1 when there are any, so that another program can stop (Day 40)."""
    problems = find_problems(Path("."), os.environ)
    for problem in problems:
        print(f"[ ] {problem}")
    print("Not ready yet." if problems else "Ready.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
