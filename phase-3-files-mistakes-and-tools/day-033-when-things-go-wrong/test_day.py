"""Day 33: When Things Go Wrong."""

import ast

import pytest


def test_fix_me(run, work):
    assert run("fix_me.py").ok().lines == ["Not a number: five hundred", "Total: 1200"]
    tree = ast.parse((work / "fix_me.py").read_text(encoding="utf-8"))
    caught = [ast.unparse(node.type) for node in ast.walk(tree) if isinstance(node, ast.ExceptHandler) and node.type]
    assert caught == ["ValueError"], "catch only ValueError, so that other mistakes can be seen"


def test_ask(run):
    result = run("ask.py", stdin="five hundred\n\n1500\n").ok()
    assert result.out.count("Please type a number.") == 2
    assert "Thank you for KES 1,500" in result.out


def test_ask_when_the_first_answer_is_good(run):
    result = run("ask.py", stdin="500\n").ok()
    assert "Please type a number." not in result.out
    assert "Thank you for KES 500" in result.out


def test_to_amount(load):
    to_amount = load("safe.py").to_amount
    assert to_amount(" 500\n") == 500
    assert to_amount("0") == 0
    assert to_amount("five hundred") is None
    assert to_amount("") is None


def test_to_amount_catches_only_value_error(load):
    to_amount = load("safe.py").to_amount
    with pytest.raises(TypeError):  # a list isn't bad typing by a member. It's a mistake in a program
        to_amount([500])


def test_read_amounts(load):
    assert load("safe.py").read_amounts("amounts.txt") == ([500, 700], ["five hundred", "1,000"])


def test_read_amounts_passes_on_a_missing_file(load):
    read_amounts = load("safe.py").read_amounts
    with pytest.raises(FileNotFoundError):
        read_amounts("nothing.txt")


def test_report(load, work):
    report = load("safe.py").report
    assert report("amounts.txt") == "Total: KES 1,200 (2 lines were not numbers)"
    (work / "good.txt").write_text("500\n1000\n", encoding="utf-8")
    assert report("good.txt") == "Total: KES 1,500"
    assert report("box.txt") == "There is no file called box.txt"


def test_kata_the_first_one_that_works(load):
    first_number = load("kata.py").first_number
    assert first_number(["soon", "", "300", "500"]) == 300
    assert first_number(["0", "500"]) == 0
    assert first_number(["soon", "later"]) is None, "None of them is a number"
    assert first_number([]) is None
    assert first_number(["7", "x"]) == 7
