"""Day 24: Who Is Missing?"""


def test_missing(load):
    missing = load("who.py").missing
    members = ["Halima", "Kevin", "Njeri", "Musa"]
    assert missing(members, ["Njeri", "Guest", "Halima"]) == {"Kevin", "Musa"}, "a set of members, and no visitors"
    assert missing(members, members) == set(), "when everybody is there, return an empty set"
    assert missing(members, []) == set(members)


def test_every_time(load):
    every_time = load("who.py").every_time
    assert every_time(["Halima", "Kevin"], ["Kevin", "Halima", "Musa"], ["Halima", "Musa"]) == {"Halima"}
    assert every_time(["Halima"], ["Kevin"], ["Halima", "Kevin"]) == set()


def test_signed_twice(load):
    signed_twice = load("who.py").signed_twice
    assert signed_twice(["Otieno", "Halima", "Otieno"]) is True
    assert signed_twice(["Otieno", "Halima"]) is False
    assert signed_twice([]) is False


def test_without_doubles(load):
    without_doubles = load("who.py").without_doubles
    names = ["Otieno", "Halima", "Otieno", "Zawadi", "Achieng", "Halima"]
    assert without_doubles(names) == ["Otieno", "Halima", "Zawadi", "Achieng"], "a list, in the old order"
    assert len(names) == 6, "make a new list, and leave the old one as it is"
    assert without_doubles([]) == []


def test_kata_all_five_vowels(load):
    missing_vowels = load("kata.py").missing_vowels
    assert missing_vowels("Umoja") == {"e", "i"}
    assert missing_vowels("AEIOU") == set()
    assert missing_vowels("") == {"a", "e", "i", "o", "u"}
