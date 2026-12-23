"""Day 25: Messy Names."""


def test_clean_name(load):
    clean_name = load("clean.py").clean_name
    assert clean_name("  halima   YUSUF ") == "Halima Yusuf"
    assert clean_name("Kevin Mutua") == "Kevin Mutua"
    assert clean_name("musa") == "Musa"
    assert clean_name("wanjiku NG'ANG'A") == "Wanjiku Ng'ang'a", "use capitalize() on each part, not title()"


def test_clean_phone(load):
    clean_phone = load("clean.py").clean_phone
    good = ["0700000105", "0700 000 105", "+254700000105", "254700000105", " +254 700-000-105 "]
    for typed in good:
        assert clean_phone(typed) == "0700000105", f"clean_phone({typed!r}) is wrong"
    assert clean_phone("0110000105") == "0110000105", "numbers may start with 01 too"
    assert clean_phone("0700254105") == "0700254105", "254 counts only at the beginning"


def test_clean_phone_bad_numbers(load):
    clean_phone = load("clean.py").clean_phone
    assert clean_phone("0700000105") == "0700000105", "a good number must come back"
    bad = ["", "07000", "07000001055", "0700000l05", "0200000105", "700000105", "+0700000105", "Halima"]
    for typed in bad:
        assert clean_phone(typed) is None, f"clean_phone({typed!r}) should be None"


def test_read_member(load):
    read_member = load("clean.py").read_member
    halima = {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500}
    assert read_member("halima yusuf, 0700 000 105, 4500") == halima, "savings must be a number, not text"
    assert read_member("  KEVIN mutua,+254700000104,0") == {"name": "Kevin Mutua", "phone": "0700000104", "savings": 0}
    assert read_member("Musa Hassan, 07001, 500") is None, "a bad phone number gives None"


def test_kata_halima_kevin_and_njeri(load):
    say = load("kata.py").say
    assert say(["Halima", "Kevin", "Njeri"]) == "Halima, Kevin and Njeri"
    assert say(["Halima", "Kevin"]) == "Halima and Kevin"
    assert say(["Halima"]) == "Halima"
    assert say([]) == "nobody"
    assert say(["Halima", "Kevin", "Njeri", "Musa"]) == "Halima, Kevin, Njeri and Musa"
