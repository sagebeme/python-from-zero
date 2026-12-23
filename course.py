#!/usr/bin/env python3
"""Your helper for the whole course. Type these in the course's folder:

    python course.py check                  is my computer ready?
    python course.py run 1 hello.py         run one of your files for Day 1
    python course.py test 1                 check your work for Day 1
    python course.py serve 67               start Day 67's web app (from Day 67 on)

Add --solution to use our answer instead of yours: python course.py run 1 hello.py --solution
On a Mac or Linux, type python3 instead of python until you've made your .venv.
"""

import os
import subprocess
import sys
from importlib.util import find_spec
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLDEST = (3, 12)


def stop(message: str) -> None:
    """End the program with a message for the learner."""
    sys.exit(message)


def find_day(text: str) -> Path:
    """The folder of a day, from its number as typed."""
    if not text.isdigit():
        stop(f"'{text}' isn't a day number. Try: python course.py test 1")
    folders = list(ROOT.glob(f"phase-*/day-{int(text):03d}-*"))
    if not folders:
        stop(f"There's no Day {text}. The days go from 1 to 100.")
    return folders[0]


def settings() -> dict[str, str]:
    """This computer's settings, plus the lines NAME=value of the course's own .env file, if there is one."""
    found = {}
    if (ROOT / ".env").is_file():
        for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
            name, equals, value = line.partition("=")
            if equals and not line.lstrip().startswith("#"):
                found[name.strip()] = value.strip().strip("\"'")
    return {**found, **os.environ, "PYTHONUTF8": "1"}


def start(day: Path, which: str, command: list[str]) -> int:
    """Run a command in the day's folder. Without AI settings, the AI days get the practice AI."""
    env = settings()
    practice = None
    if int(day.name.split("-")[1]) >= 81 and "AI_BASE_URL" not in env:
        sys.path.insert(0, str(ROOT / "tools"))
        from practice_ai import PracticeAI

        practice = PracticeAI(day / "practice_ai.json")
        env |= practice.settings()
        print("(Using the practice AI: prepared answers, no internet.)", file=sys.stderr)
    try:
        return subprocess.run(command, cwd=day / which, env=env).returncode
    except KeyboardInterrupt:
        return 130
    finally:
        if practice:
            practice.close()


def run(day: Path, which: str, args: list[str]) -> int:
    """Run one Python file of the day."""
    if not args:
        files = sorted(p.name for p in (day / which).glob("*.py"))
        stop(f"Which file? Day {int(day.name.split('-')[1])} has: {', '.join(files)}")
    if not (day / which / args[0]).is_file():
        stop(f"There's no {args[0]} in {day / which}")
    return start(day, which, [sys.executable, *args])


def test(day: Path, which: str, args: list[str]) -> int:
    """Run the day's tests."""
    if not find_spec("pytest"):
        stop("pytest is missing. Have you switched on your .venv? See 'Setting up' in README.md")
    command = [sys.executable, "-m", "pytest", "-q", "-rs", "--tb=short", str(day / "test_day.py"), *args]
    env = {**os.environ, "COURSE_TARGET": which, "PYTHONUTF8": "1"}
    return subprocess.run(command, cwd=ROOT, env=env).returncode


def serve(day: Path, which: str, args: list[str]) -> int:
    """Start the day's web app, app.py, on this computer only. It restarts when a file changes."""
    if not find_spec("uvicorn"):
        stop("uvicorn is missing. Install the later packages: pip install -r requirements-later.txt")
    print("Open http://127.0.0.1:8000 in your browser. Ctrl+C stops the app.", file=sys.stderr)
    return start(day, which, [sys.executable, "-m", "uvicorn", "app:app", "--reload", *args])


def check() -> int:
    """Say what this computer has, and what's missing."""
    version = ".".join(map(str, sys.version_info[:3]))
    new_enough = sys.version_info >= OLDEST
    print(f"Python {version}: {'fine' if new_enough else 'too old, you need 3.12 or newer'}")
    print(f"pytest: {'fine' if find_spec('pytest') else 'missing. See Setting up in README.md'}")
    later = ["ruff", "requests", "pandas", "fastapi", "openai"]
    missing = [name for name in later if not find_spec(name)]
    print(f"Packages from Day 38 on: {'not yet, and that is fine until then' if missing else 'fine'}")
    print(f"AI from Day 81 on: {settings().get('AI_BASE_URL', 'the practice AI')}")
    return 0 if new_enough and find_spec("pytest") else 1


def main(args: list[str]) -> int:
    """Read the command and do it."""
    which = "solution" if "--solution" in args else "starter"
    args = [a for a in args if a != "--solution"]
    commands = {"run": run, "test": test, "serve": serve}
    if args == ["check"]:
        return check()
    if len(args) < 2 or args[0] not in commands:
        print(__doc__)
        return 2
    return commands[args[0]](find_day(args[1]), which, args[2:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
