#!/usr/bin/env python3
"""Writes what's made from the lessons: site/assets/course.js (the website's data), SOURCES.md (every link in the
lessons' "Sources" sections) and each phase's README.md (its list of days). All are committed.

    python tools/sitedata.py           # write them
    python tools/sitedata.py --check   # fail if one is out of date (CI runs this)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = [
    ("README.md", "About the course, and setting up"),
    ("SYLLABUS.md", "All hundred days"),
    ("GLOSSARY.md", "Glossary"),
    ("CODING-RULES.md", "How we write code"),
    ("WORKING-WITH-AI.md", "Learning with AI tools"),
    ("SOURCES.md", "Sources"),
]


def section(readme: str, heading: str) -> str:
    """The text under "## heading", up to the next heading."""
    found = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", readme, re.S | re.M)
    if not found:
        raise SystemExit(f"no section '{heading}'")
    return found.group(1).strip()


def build() -> dict:
    """Everything the website knows about the course."""
    phases, days = [], []
    parts = re.split(r"^## Phase ", (ROOT / "SYLLABUS.md").read_text(encoding="utf-8"), flags=re.M)[1:]
    for number, (part, folder) in enumerate(zip(parts, sorted(ROOT.glob("phase-*")), strict=True), 1):
        numbers = []
        for row in re.finditer(r"^\| (\d+) \| (.+?) \| (.+) \|$", part, re.M):
            day = next(folder.glob(f"day-{int(row[1]):03d}-*"))
            readme = (day / "README.md").read_text(encoding="utf-8")
            if f"# Day {row[1]}: {row[2]}\n" not in readme:
                raise SystemExit(f"Day {row[1]}: the title in README.md isn't the one in SYLLABUS.md")
            starter = day / "starter"
            files = sorted(p.relative_to(starter).as_posix() for p in starter.rglob("*") if p.is_file())
            files = [f for f in files if "__pycache__" not in f]
            kata = re.search(r"^## The kata: (.+)$", readme, re.M)
            first = re.search(rf"^\s*(python course\.py (?:run|serve) {row[1]}\b.*)$", readme, re.M)
            days.append(
                {
                    "day": int(row[1]),
                    "phase": number,
                    "title": row[2],
                    "teaches": row[3],
                    "dir": f"{folder.name}/{day.name}",
                    "files": files,
                    "kata": kata[1] if kata else "",
                    "run": first[1] if first else "",  # the first command in the lesson that starts its program
                }
            )
            numbers.append(int(row[1]))
        phases.append(
            {
                "phase": number,
                "title": part.split("\n", 1)[0].split(": ", 1)[1],
                "dir": folder.name,
                "learn": re.search(r"^Learn: (.+?)\s*$", part, re.M)[1],
                "ends": re.search(r"^Ends with: (.+)$", part, re.M)[1],
                "first": numbers[0],
                "last": numbers[-1],
            }
        )
    guides = [{"path": path, "title": title} for path, title in GUIDES]
    guides += [{"path": f"{p['dir']}/README.md", "title": f"Phase {p['phase']}: {p['title']}"} for p in phases]
    return {"phases": phases, "days": days, "guides": guides}


def sources(course: dict) -> str:
    """SOURCES.md: each lesson's links, by day."""
    lines = [
        "# Sources",
        "",
        "Where the facts in each lesson come from. Official documentation first. "
        "This list is made from the lessons by `tools/sitedata.py`.",
        "",
    ]
    for phase in course["phases"]:
        lines += [f"## Phase {phase['phase']}: {phase['title']}", ""]
        for day in (d for d in course["days"] if d["phase"] == phase["phase"]):
            text = section((ROOT / day["dir"] / "README.md").read_text(encoding="utf-8"), "Sources")
            links = re.findall(r"\[(?:[^\]]+)\]\(https?://[^\s]+\)", text)
            if links:
                lines.append(f"- **Day {day['day']}**: " + " · ".join(links))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def phase_page(phase: dict, days: list[dict]) -> str:
    """A phase's README.md: what it's about, and its days."""
    lines = [
        f"# Phase {phase['phase']}: {phase['title']}",
        "",
        f"**You learn:** {phase['learn']}.",
        "",
        f"**It ends with:** {phase['ends']}.",
        "",
        "| Day | The job | What it teaches |",
        "|---|---|---|",
    ]
    for day in days:
        lines.append(f"| {day['day']} | [{day['title']}]({day['dir'].split('/')[1]}/README.md) | {day['teaches']} |")
    first = phase["first"]
    lines += [
        "",
        "```bash",
        f"python course.py test {first}",
        "```",
        "",
        "How a day works, and how to set up your computer, is in the [main README](../README.md).",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    """Write the files, or with --check only compare. Returns 1 if --check finds a difference."""
    course = build()
    wanted = {
        ROOT / "site/assets/course.js": "// Made by tools/sitedata.py from SYLLABUS.md and the lessons. Don't edit.\n"
        f"window.COURSE = {json.dumps(course, indent=1, ensure_ascii=False)};\n",
        ROOT / "SOURCES.md": sources(course),
    }
    for phase in course["phases"]:
        days = [d for d in course["days"] if d["phase"] == phase["phase"]]
        wanted[ROOT / phase["dir"] / "README.md"] = phase_page(phase, days)
    if "--check" in sys.argv[1:]:
        old = [f for f, text in wanted.items() if not f.is_file() or f.read_text(encoding="utf-8") != text]
        for file in old:
            print(f"{file.relative_to(ROOT)} is out of date. Run python tools/sitedata.py")
        return 1 if old else 0
    for file, text in wanted.items():
        file.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {file.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
