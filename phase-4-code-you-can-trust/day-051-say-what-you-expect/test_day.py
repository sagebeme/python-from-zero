"""Day 51: Say What You Expect."""

import subprocess
import sys
from pathlib import Path
from typing import get_type_hints

import pytest

COURSE = Path(__file__).resolve().parents[2]


@pytest.fixture
def checked(work, tmp_path_factory):
    """checked("hints.py") fails the test with what mypy or Ruff says about the file, if they say anything."""

    def checked(file: str) -> None:
        cache = tmp_path_factory.getbasetemp() / "mypy"  # shared by this day's tests: only the first run is slow
        text = (work / file).read_text(encoding="utf-8")
        for trick in ("type: ignore", "noqa", "Any"):
            assert trick not in text, f"'{trick}' in {file} only makes the checker look away. Write the real type."
        for name, command in {
            "mypy": ["mypy", "--strict", "--no-color-output", "--cache-dir", str(cache), file],
            "Ruff": ["ruff", "check", "--no-cache", "--output-format=concise", "--config",
                     str(COURSE / "pyproject.toml"), file],
        }.items():  # fmt: skip
            p = subprocess.run([sys.executable, "-m", *command], cwd=work, capture_output=True, text=True,
                               encoding="utf-8", timeout=120)  # fmt: skip
            if "No module named" in p.stderr:
                pytest.fail(f"{name} is missing. Install it: pip install -r requirements-later.txt", False)
            if p.returncode:
                pytest.fail(f"{name} says about {file}:\n{p.stdout}{p.stderr}", False)

    return checked


def test_hints_are_complete(checked):
    checked("hints.py")


def test_hints_are_true(load):
    module = load("hints.py")
    assert get_type_hints(module.find_phone).get("return") == (str | None), "find_phone can return None. Say so"
    assert get_type_hints(module.show).get("return") is str
    assert get_type_hints(module.fine_total) == {"late": int, "absent": int, "return": int}
    assert module.fine_total(2, 1) == 200
    assert module.show(1500) == "KES 1,500"
    assert module.find_phone({"Kevin": "0700000104"}, "Halima") is None
    assert module.biggest_first({"Kevin": 1500, "Halima": 4000}) == [("Halima", 4000), ("Kevin", 1500)]


def test_fix_me_satisfies_the_checkers(checked):
    checked("fix_me.py")


def test_fix_me_prints_the_right_thing(run):
    assert run("fix_me.py").ok().lines == [
        "Fines: KES 150",
        "To 0700000104: please bring KES 50",
        "No phone number for Musa Hassan",
    ]


def test_kata_the_last_payment(load):
    last_payment = load("kata.py").last_payment
    payments = [("Kevin", 500), ("Halima", 600), ("Kevin", 200)]
    assert last_payment(payments, "Kevin") == 200
    assert last_payment(payments, "Halima") == 600
    assert last_payment(payments, "Musa") is None
    assert last_payment([], "Kevin") is None


def test_kata_has_hints(checked):
    checked("kata.py")
