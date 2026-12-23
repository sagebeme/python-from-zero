"""Day 27: A List in One Line."""

import ast

import pytest

COMPREHENSIONS = (ast.ListComp, ast.DictComp, ast.SetComp, ast.GeneratorExp)


@pytest.fixture
def members():
    return [
        {"name": "Njeri Kamau", "phone": "0700000103", "savings": 6000},
        {"name": "Kevin Mutua", "phone": "0700000104", "savings": 1500},
        {"name": "Kevin Otieno", "phone": "0700000105", "savings": 4500},
    ]


def has_comprehension(path, function):
    """Whether the function with this name, in this file, uses a comprehension."""
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef) and node.name == function:
            return any(isinstance(part, COMPREHENSIONS) for part in ast.walk(node))
    return False


def test_names_of(load, work, members):
    names_of = load("short.py").names_of
    assert names_of(members) == ["Njeri Kamau", "Kevin Mutua", "Kevin Otieno"]
    assert names_of([]) == []
    assert has_comprehension(work / "short.py", "names_of"), "it works, now write it as a comprehension"


def test_phones_below(load, work, members):
    phones_below = load("short.py").phones_below
    assert phones_below(members, 4500) == ["0700000104"], "less than 4,500: exactly 4,500 doesn't count"
    assert phones_below(members, 9000) == ["0700000103", "0700000104", "0700000105"]
    assert has_comprehension(work / "short.py", "phones_below"), "it works, now write it as a comprehension"


def test_phone_book(load, work, members):
    phone_book = load("short.py").phone_book
    assert phone_book(members[:2]) == {"0700000103": "Njeri Kamau", "0700000104": "Kevin Mutua"}
    assert phone_book([]) == {}
    assert has_comprehension(work / "short.py", "phone_book"), "it works, now write it as a comprehension"


def test_first_names(load, work, members):
    first_names = load("short.py").first_names
    assert first_names(members) == {"Njeri", "Kevin"}, "a set, so Kevin is in it once"
    assert has_comprehension(work / "short.py", "first_names"), "it works, now write it as a comprehension"


def test_too_clever(load, work, members):
    reminders = load("too_clever.py").reminders
    paid = {"0700000103": 500, "0700000104": 200}
    assert reminders(members, paid) == ["Kevin Mutua: 300 missing", "Kevin Otieno: nothing yet"]
    assert reminders(members, {"0700000103": 0, "0700000104": 900, "0700000105": 500}) == ["Njeri Kamau: 500 missing"]
    assert not has_comprehension(work / "too_clever.py", "reminders"), "rewrite it as a normal loop"


def test_kata_everybody_shakes_hands(load):
    handshakes = load("kata.py").handshakes
    assert handshakes(["Halima", "Kevin", "Njeri"]) == [("Halima", "Kevin"), ("Halima", "Njeri"), ("Kevin", "Njeri")]
    assert handshakes(["Halima"]) == [], "one person alone shakes nobody's hand"
    assert len(handshakes([f"Member {number}" for number in range(12)])) == 66
