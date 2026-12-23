"""Day 28: Project: The Members' Book."""

import pytest


@pytest.fixture
def members():
    return [
        {"name": "Njeri Kamau", "phone": "0700000103", "savings": 6000},
        {"name": "Kevin Mutua", "phone": "0700000104", "savings": 1500},
        {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500},
    ]


def test_find_member(load, members):
    find_member = load("book.py").find_member
    assert find_member(members, "0700000105") is members[2]
    assert find_member(members, "+254 700 000 105") is members[2], "clean the number first"
    assert find_member(members, "0700000199") is None
    assert find_member(members, "Halima") is None


def test_add_member(load, members):
    add_member = load("book.py").add_member
    new = add_member(members, " musa  HASSAN", "0700 000 112")
    assert new == {"name": "Musa Hassan", "phone": "0700000112", "savings": 0}
    assert len(members) == 4 and members[3] == new, "the new member should be at the end of the list"


def test_add_member_refuses(load, members):
    add_member = load("book.py").add_member
    assert add_member(members, "Musa Hassan", "0700000112") is not None, "a good member should be added and returned"
    assert add_member(members, "Somebody Else", "254700000105") is None, "Halima has this number already"
    assert add_member(members, "Zawadi Ali", "07001") is None, "this phone number is bad"
    assert add_member(members, "   ", "0700000110") is None, "the name is empty"
    assert len(members) == 4, "a member who was refused is in the book anyway"


def test_pay(load, members):
    pay = load("book.py").pay
    assert pay(members, "0700 000 105", 500) is members[2], "return the member who paid"
    assert members[2]["savings"] == 5000
    assert pay(members, "0700000199", 500) is None, "nobody has this number"
    assert pay(members, "0700000105", 0) is None, "0 shillings isn't a payment"
    assert pay(members, "0700000105", -500) is None, "a payment can't be less than 0"
    assert [member["savings"] for member in members] == [6000, 1500, 5000], "a refused payment changed the book"


def test_search(load, members):
    search = load("book.py").search
    assert search(members, "KAM") == [members[0]]
    assert search(members, "u") == members, "every one of these names has a u"
    assert search(members, "Musa") == []


def test_ranking(load, members):
    ranking = load("book.py").ranking
    members.append({"name": "Achieng Were", "phone": "0700000106", "savings": 4500})
    ranked = ranking(members)
    assert ranked is not None, "ranking gave back None: is a `return` missing?"
    names = [member["name"] for member in ranked]
    assert names == ["Njeri Kamau", "Achieng Were", "Halima Yusuf", "Kevin Mutua"], "equal savings: by name"
    assert members[1]["name"] == "Kevin Mutua", "return a new list, and leave the book in its order"


def test_total_savings(load, members):
    total_savings = load("book.py").total_savings
    assert total_savings(members) == 12000
    assert total_savings([]) == 0


def use(run, *typed):
    """Run main.py, type these lines and then 0, and return what it printed."""
    return run("main.py", stdin="\n".join([*typed, "0"]) + "\n").ok().out


def test_menu_add_and_search(run):
    out = use(run, "1", "musa hassan", "0700 000 112", "3", "mus")
    assert "Added Musa Hassan." in out
    assert "Musa Hassan, 0700000112, KES 0" in out
    assert "Njeri Kamau, 0700000103" not in out, "searching for mus should find only Musa"
    assert "Asante!" in out


def test_menu_pay_rank_and_total(run):
    out = use(run, "2", "0700000105", "2000", "4", "5")
    assert "Halima Yusuf now has KES 6,500." in out
    assert "1. Halima Yusuf: KES 6,500" in out
    assert "3. Kevin Mutua: KES 1,500" in out
    assert "Together: KES 14,000" in out


def test_menu_says_no(run):
    out = use(run, "1", "Somebody", "0700000105", "2", "0700000105", "a lot", "3", "xyz", "9")
    assert "Not added. Check the name and the number." in out
    assert "Not written down. Check the number and the amount." in out
    assert "Nobody found." in out
    assert "Please choose 0 to 5." in out


def test_kata_how_far_are_we(load):
    bar = load("kata.py").bar
    assert bar(12000, 20000) == "############--------"
    assert bar(0, 20000) == "-" * 20
    assert bar(999, 1000, width=10) == "#########-", "round down: the bar is full only when the goal is reached"
    assert bar(25000, 20000) == "#" * 20, "more than the goal is a full bar, not a longer one"
