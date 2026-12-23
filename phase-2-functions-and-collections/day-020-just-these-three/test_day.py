"""Day 20: Just These Three."""


def test_fix_me(run, load):
    assert run("fix_me.py").ok().lines == ["[500, 700, 600]"]
    paid = [0, 0, 0, 0]
    assert load("fix_me.py").remove_zeros(paid) is None
    assert paid == [], "a zero is left: the loop skipped it"


def test_last_ones(load):
    last_ones = load("pieces.py").last_ones
    amounts = [500, 500, 0, 700, 600]
    assert last_ones(amounts, 3) == [0, 700, 600]
    assert last_ones(amounts, 1) == [600], "one amount is still a list"
    assert last_ones(amounts, 9) == amounts, "when there are fewer, return them all"
    assert last_ones(amounts, 0) == [], "the last 0 amounts are no amounts"
    assert amounts == [500, 500, 0, 700, 600], "the list that was passed in has changed"


def test_numbered(load):
    numbered = load("pieces.py").numbered
    assert numbered(["Atieno", "Ouma", "Njeri"]) == ["1. Atieno", "2. Ouma", "3. Njeri"]
    assert numbered(["Kevin", "Kevin"]) == ["1. Kevin", "2. Kevin"], "two people can have the same name"
    assert numbered([]) == []


def test_add_guest(load):
    add_guest = load("pieces.py").add_guest
    assert add_guest("Zawadi", ["Musa"]) == ["Musa", "Zawadi"]
    assert add_guest("Halima") == ["Halima"]
    assert add_guest("Kevin") == ["Kevin"], "the guest of the call before is still there: don't use [] as a default"
    empty = []
    add_guest("Musa", empty)
    assert empty == ["Musa"], "a list that was passed in should be used, even an empty one: ask `is None`"


def test_kata_tables_of_four(load):
    tables = load("kata.py").tables
    names = ["Atieno", "Ouma", "Njeri", "Kevin", "Halima"]
    assert tables(names, 2) == [["Atieno", "Ouma"], ["Njeri", "Kevin"], ["Halima"]]
    assert tables(names, 5) == [names]
    assert tables(names, 4) == [names[:4], ["Halima"]]
    assert tables([], 4) == []
