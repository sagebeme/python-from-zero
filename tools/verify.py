#!/usr/bin/env python3
"""Proves the course works. For every day (or only the days you name):

1. the folder has README.md, test_day.py, and starter/ and solution/ holding the same file names, and the README has
   every section;
2. the README's examples are true: a ```python block followed by an ```output block is run and must print exactly
   that, a ```pycon block is checked line by line, and every other ```python block must at least be valid Python;
3. solution/ and test_day.py pass Ruff, and nothing has Windows line endings;
4. every test passes against solution/, with nothing skipped;
5. every test fails against the untouched starter/, so the tests really check the work
   (a test marked @pytest.mark.passes_on_starter is allowed to pass).

    python tools/verify.py            # every day
    python tools/verify.py 1 2 14     # just those days
    python tools/verify.py 1-13       # a range

Needs tools/requirements.txt. Exits with 1 if anything is wrong.
"""

from __future__ import annotations

import doctest
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Lock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from practice_ai import PracticeAI  # noqa: E402

CACHES = {"__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache"}
HEADINGS = (
    "## The brief", "## What you'll use", "## Predict first", "## Steps", "## The kata", "## When you're stuck",
    "## Check yourself", "## Sources",
)  # fmt: skip
BROKEN = "# broken on purpose"  # the first line of a starter file that Python can't read until you repair it
WORKERS = int(os.environ.get("COURSE_WORKERS", "4"))
PRINTING = Lock()  # doctest takes over sys.stdout for the whole program, so only one day at a time may use it


def chosen_days(args: list[str]) -> list[Path]:
    """The day folders `args` ask for ("4", "1-13"), or all of them when there are no arguments."""
    numbers: set[int] = set()
    for arg in args:
        first, _, last = arg.partition("-")
        numbers.update(range(int(first), int(last or first) + 1))
    folders = sorted(ROOT.glob("phase-*/day-*"), key=lambda p: p.name)
    return [f for f in folders if not numbers or int(f.name.split("-")[1]) in numbers]


def files_in(folder: Path) -> set[str]:
    """Every file under `folder`, relative to it, leaving out caches."""
    return {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and not set(p.parts) & CACHES}


def compiles(code: str) -> str | None:
    """Python's complaint about `code`, or None if it's valid."""
    try:
        compile(code, "example", "exec")
    except SyntaxError as error:
        return str(error)
    return None


def check_files(day: Path) -> list[str]:
    """What's wrong with a day's files, without running them. An empty list means they're fine."""
    missing = [n for n in ("README.md", "test_day.py", "starter", "solution") if not (day / n).exists()]
    if missing:
        return [f"missing {n}" for n in missing]
    problems = []
    starter, solution = files_in(day / "starter"), files_in(day / "solution")
    if starter != solution:
        problems.append(f"starter/ and solution/ hold different files: {sorted(starter ^ solution)}")
    readme = (day / "README.md").read_text(encoding="utf-8")
    problems += [f"README.md has no '{h}' section" for h in HEADINGS if h not in readme]
    problems += [f"Windows line endings: {f}" for f in files_in(day) if b"\r\n" in (day / f).read_bytes()]
    for file in (day / "starter").rglob("*.py"):
        code = file.read_text(encoding="utf-8")
        if not code.startswith(BROKEN) and (complaint := compiles(code)):
            problems.append(f"starter/{file.name} isn't valid Python: {complaint}")
    return problems


def run_example(day: Path, code: str) -> str:
    """What a README example prints, run in a copy of the day's solution. A crash adds the error's last line."""
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp) / "work"
        shutil.copytree(day / "solution", folder, ignore=shutil.ignore_patterns("__pycache__"))
        env = {**os.environ, "PYTHONUTF8": "1", "MPLBACKEND": "Agg", "NO_COLOR": "1"}
        practice = PracticeAI(day / "practice_ai.json") if (day / "practice_ai.json").is_file() else None
        if practice:
            env |= practice.settings()
        try:  # two minutes, because starting a web server can be very slow on GitHub's Macs (a name lookup)
            p = subprocess.run([sys.executable, "-B", "-"], input=code, cwd=folder, env=env, capture_output=True,
                               text=True, encoding="utf-8", timeout=120)  # fmt: skip
        except subprocess.TimeoutExpired:
            return "(still running after 2 minutes)"
        finally:
            if practice:
                practice.close()
    return p.stdout + (p.stderr.strip().splitlines()[-1] if p.returncode else "")


def tidy(text: str) -> str:
    """Text without spaces at the ends of lines or empty lines around it."""
    return "\n".join(line.rstrip() for line in text.strip("\n").splitlines()).strip()


def check_examples(day: Path) -> list[str]:
    """README examples that aren't true."""
    if not (day / "README.md").is_file() or not (day / "solution").is_dir():
        return []
    readme = (day / "README.md").read_text(encoding="utf-8")
    problems = []
    between = r"(?:\s|</?details>|<summary>[^\n]*</summary>)*"
    for block in re.finditer(rf"^```python\n(.*?)^```\n(?:{between}```output\n(.*?)^```)?", readme, re.S | re.M):
        code, wanted = block.groups()
        first = code.splitlines()[0] if code else ""
        if wanted is None:
            if complaint := compiles(code):
                problems.append(f"README example isn't valid Python ({complaint}): {first}")
            continue
        got = run_example(day, code)
        if tidy(got) != tidy(wanted):
            problems.append(f"README example '{first}' printed:\n         " + tidy(got).replace("\n", "\n         "))
    parser = doctest.DocTestParser()
    for block in re.findall(r"^```pycon\n(.*?)^```", readme, re.S | re.M):
        test = parser.get_doctest(block, {"__name__": "__main__"}, day.name, None, 0)
        said: list[str] = []
        options = doctest.ELLIPSIS | doctest.NORMALIZE_WHITESPACE | doctest.IGNORE_EXCEPTION_DETAIL
        with PRINTING:
            doctest.DocTestRunner(optionflags=options, verbose=False).run(test, out=said.append)
        if said:
            problems.append("README pycon example is wrong: " + " ".join("".join(said).split())[-300:])
    return problems


def ruff(days: list[Path]) -> dict[str, list[str]]:
    """Ruff's complaints about the days' solutions and tests, by day."""
    p = subprocess.run([sys.executable, "-m", "ruff", "check", "--output-format=concise", *map(str, days)],
                       cwd=ROOT, capture_output=True, text=True)  # fmt: skip
    found: dict[str, list[str]] = defaultdict(list)
    for line in p.stdout.splitlines():
        if line.startswith("phase-") or line.startswith(str(ROOT)):
            line = line.removeprefix(f"{ROOT}/")
            found["/".join(line.split("/")[:2])].append(f"Ruff: {line}")
    if p.returncode > 1:
        found["ruff"].append(p.stderr.strip())
    return found


def run_pytest(days: list[Path], which: str) -> dict[str, list[dict]]:
    """Run the days' tests against "starter" or "solution". Returns each day's outcomes, by day folder."""
    with tempfile.NamedTemporaryFile(suffix=".jsonl", delete=False) as report:
        path = report.name
    env = {**os.environ, "COURSE_TARGET": which, "COURSE_REPORT": path}
    # Two runs share the processors, so each gets half the workers. For a few days, starting workers isn't worth it.
    workers = ["-n", str(max(1, WORKERS // 2)), "--dist", "loadfile"] if len(days) > 3 else ["-p", "no:xdist"]
    subprocess.run([sys.executable, "-m", "pytest", "-q", *workers, "--tb=no",
                    *[str(d / "test_day.py") for d in days]], cwd=ROOT, env=env, stdout=subprocess.DEVNULL)  # fmt: skip
    by_day: dict[str, list[dict]] = defaultdict(list)
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        entry = json.loads(line)
        by_day[entry["nodeid"].split("/test_day.py")[0]].append(entry)
    os.unlink(path)
    return by_day


def main(argv: list[str]) -> int:
    """Check the days in `argv`, print a line for each, and return the exit status."""
    if any(not re.fullmatch(r"\d+(-\d+)?", a) for a in argv):
        print(__doc__)
        return 2
    days = chosen_days(argv)
    if not days:
        print("No days found.")
        return 1
    key = {d: d.relative_to(ROOT).as_posix() for d in days}
    problems: dict[str, list[str]] = defaultdict(list)
    testable = [d for d in days if (d / "test_day.py").is_file()]
    with ThreadPoolExecutor(3) as stages, ThreadPoolExecutor(WORKERS) as pool:  # none of these needs another's result
        style = stages.submit(ruff, days)
        solutions = stages.submit(run_pytest, testable, "solution")
        starters = stages.submit(run_pytest, testable, "starter")
        files, examples = pool.map(check_files, days), pool.map(check_examples, days)
        for day, found, untrue in zip(days, files, examples, strict=True):
            problems[key[day]] += found + untrue
        for name, lines in style.result().items():
            problems[name] += lines
        solution, starter = solutions.result(), starters.result()
    total = 0
    for day in testable:
        name = key[day]
        total += len(solution[name])
        if not solution[name]:
            problems[name].append("no tests ran against solution/")
        for t in solution[name]:
            if t["outcome"] != "passed":
                problems[name].append(f"solution {t['outcome']} ({t['when']}): {t['nodeid'].split('::', 1)[1]}")
        for t in starter[name]:
            if t["outcome"] != "failed" and not t["passes_on_starter"]:
                problems[name].append(f"starter {t['outcome']}, so it proves nothing: {t['nodeid'].split('::', 1)[1]}")
    for name in dict.fromkeys([*key.values(), *problems]):
        print(("FAIL " if problems[name] else "ok   ") + name)
        for problem in problems[name]:
            print(f"       {problem}")
    bad = sum(bool(p) for p in problems.values())
    print(f"\n{len(days)} days, {total} tests, {bad} with problems.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
