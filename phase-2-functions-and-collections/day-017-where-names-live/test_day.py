"""Day 17: Where Names Live."""

import ast


def uses_global(path):
    """Whether a file has the word `global` as an instruction (in a comment it doesn't count)."""
    return any(isinstance(node, ast.Global) for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))))


def test_fix_me(run, load, work):
    assert run("fix_me.py").ok().lines == ["In the box: KES 1,250"]
    assert not uses_global(work / "fix_me.py"), "it works, but do it without `global`"
    collect = load("fix_me.py").collect
    assert 1500 in (collect(1000, 500), collect(500, 1000)), "collect should return the new amount"


def test_expected(load):
    money = load("money.py")
    assert money.expected(12, 0) == 6000
    assert money.expected(12, 2) == 6100
    money.CONTRIBUTION, money.LATE_FINE = 600, 70
    assert money.expected(10, 1) == 6070, "use the constants CONTRIBUTION and LATE_FINE, don't type 500 and 50 again"


def test_box_after(load):
    box_after = load("money.py").box_after
    assert box_after(1000, 12, 2, 240) == 6860
    assert box_after(1000, 12, 2, 240) == 6860, "the second call gave a different answer: something outside has changed"
    assert box_after(0, 0, 0, 0) == 0


def test_kata_same_in_same_out(load, work):
    next_receipt = load("kata.py").next_receipt
    assert next_receipt(7) == "UM-0008"
    assert next_receipt(7) == "UM-0008", "the same call must give the same answer"
    assert next_receipt(0) == "UM-0001"
    assert next_receipt(99) == "UM-0100"
    assert next_receipt(1234) == "UM-1235"
    assert next_receipt(9999) == "UM-10000", "a long number keeps all its digits"
    assert not uses_global(work / "kata.py"), "no `global`, please"
