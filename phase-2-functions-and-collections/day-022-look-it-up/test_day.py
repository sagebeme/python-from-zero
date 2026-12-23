"""Day 22: Look It Up."""


def test_phone_of(load):
    phone_of = load("look_up.py").phone_of
    phones = {"Halima": "0700000105", "Kevin": "0700000104"}
    assert phone_of(phones, "Halima") == "0700000105"
    assert phone_of(phones, "Musa") == "not in the book"
    assert phones == {"Halima": "0700000105", "Kevin": "0700000104"}, "looking something up shouldn't change the book"


def test_report(load):
    report = load("look_up.py").report
    assert report({"Halima": 4500, "Kevin": 500}) == ["Halima: KES 4,500", "Kevin: KES 500"]
    assert report({}) == []


def test_count_late(load):
    count_late = load("look_up.py").count_late
    assert count_late(["Kevin", "Musa", "Kevin", "Kevin"]) == {"Kevin": 3, "Musa": 1}
    assert count_late([]) == {}


def test_pay(load):
    pay = load("look_up.py").pay
    savings = {"Halima": 4500}
    pay(savings, "Halima", 500)
    assert savings == {"Halima": 5000}, "pay should change the dictionary it was given"
    assert pay(savings, "Musa", 700) is None
    assert savings == {"Halima": 5000, "Musa": 700}, "a new person starts at 0"


def test_kata_who_hosts_next(load):
    winner = load("kata.py").winner
    assert winner(["Musa", "Zawadi", "Zawadi"]) == "Zawadi"
    assert winner(["Musa", "Zawadi", "Zawadi", "Musa"]) == "Musa", "when equal, the one named first wins"
    assert winner(["Kevin"]) == "Kevin"
    assert winner([]) is None
