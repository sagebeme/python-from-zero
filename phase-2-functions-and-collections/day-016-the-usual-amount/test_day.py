"""Day 16: The Usual Amount."""


def test_fix_me(run, load):
    assert run("fix_me.py").ok().lines == [
        "Kevin owes KES 500. Please pay in 3 days.",
        "Achieng owes KES 1,000. Please pay in 7 days.",
    ]
    assert load("fix_me.py").reminder("Musa", 50, 2) == "Musa owes KES 50. Please pay in 2 days."


def test_contribution(load):
    contribution = load("usual.py").contribution
    assert contribution("Halima") == "Halima paid KES 500"
    assert contribution("Achieng", 1000) == "Achieng paid KES 1,000"
    assert contribution(amount=50, name="Kevin") == "Kevin paid KES 50"


def test_fine_for(load):
    fine_for = load("usual.py").fine_for
    assert fine_for() == 0
    assert fine_for(late=True) == 50
    assert fine_for(absent=True) == 100
    assert fine_for(late=True, absent=True) == 100, "somebody absent pays 100, not 100 and 50"


def test_each_month(load):
    each_month = load("usual.py").each_month
    assert each_month(9000) == 3300
    assert each_month(1000) == 367, "round up: 1,100 divided by 3 is 366 and a bit"
    assert each_month(9000, months=1) == 9900
    assert each_month(9000, percent=0) == 3000


def test_kata_dots_in_between(load):
    dotted = load("kata.py").dotted
    assert dotted("Halima", "500", width=20) == "Halima...........500"
    assert dotted("Tea", "20") == "Tea" + "." * 25 + "20", "without a width, the line is 30 long"
    assert dotted("Tea", "20", 10, fill="-") == "Tea-----20"
    assert dotted("Wanjiku Njoroge", "1500", width=10) == "Wanjiku Njoroge.1500", "one dot, even with no room"
