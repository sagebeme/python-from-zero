"""Day 18: The List of Members."""


def test_changes(run):
    assert run("changes.py").ok().lines == ["['Atieno', 'Ouma', 'Njeri', 'Kevin', 'Halima', 'Musa']"]


def test_seat(load):
    seat = load("members.py").seat
    names = ["Atieno", "Ouma", "Njeri"]
    assert seat(names, 1) == "Atieno", "seat 1 is the first name, which has index 0"
    assert seat(names, 3) == "Njeri"


def test_at_least(load):
    at_least = load("members.py").at_least
    amounts = [500, 200, 1500, 499, 500]
    assert at_least(amounts, 500) == [500, 1500, 500], "exactly the limit counts too"
    assert amounts == [500, 200, 1500, 499, 500], "make a new list, and leave the old one as it is"
    assert at_least(amounts, 9000) == []
    assert at_least([], 500) == []


def test_summary(load):
    summary = load("members.py").summary
    assert summary([500, 500, 1500, 200]) == "4 paid, KES 2,700 together, the most was KES 1,500"
    assert summary([50]) == "1 paid, KES 50 together, the most was KES 50"
    assert summary([]) == "Nobody has paid yet."


def test_kata_the_longest_name(load):
    longest = load("kata.py").longest
    assert longest(["Musa", "Wanjiku", "Baraka"]) == "Wanjiku"
    assert longest(["Halima", "Zawadi", "Baraka"]) == "Halima", "when they're equally long, the first one counts"
    assert longest([]) == ""
