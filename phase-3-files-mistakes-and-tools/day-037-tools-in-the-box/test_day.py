"""Day 37: Tools in the Box."""


def test_most_often_late(load):
    most_often_late = load("summary.py").most_often_late
    late = ["Kevin", "Musa", "Kevin", "Zawadi", "Kevin", "Musa"]
    assert most_often_late(late, 2) == [("Kevin", 3), ("Musa", 2)]
    assert most_often_late(late, 10) == [("Kevin", 3), ("Musa", 2), ("Zawadi", 1)]
    assert most_often_late([], 3) == []


def test_group_payments(load):
    group_payments = load("summary.py").group_payments
    payments = [("Halima", 500), ("Kevin", 500), ("Halima", 700)]
    groups = group_payments(payments)
    assert groups == {"Halima": [500, 700], "Kevin": [500]}
    assert type(groups) is dict, "turn the defaultdict into a normal dictionary with dict() before you return it"


def test_box_over_time(load):
    box_over_time = load("summary.py").box_over_time
    assert box_over_time([500, 700, 500]) == [500, 1200, 1700]
    assert box_over_time([1000, -300]) == [1000, 700]
    assert box_over_time([]) == []


def test_usual_payment(load):
    usual_payment = load("summary.py").usual_payment
    assert usual_payment([500, 500, 500, 500, 20000]) == (4400, 500)
    assert usual_payment([500, 500, 501]) == (500, 500), "round the mean to a whole shilling"


def test_kata_who_cooks_together(load):
    cooking_pairs = load("kata.py").cooking_pairs
    assert cooking_pairs(["Halima", "Kevin", "Njeri"]) == [
        ("Halima", "Kevin"),
        ("Halima", "Njeri"),
        ("Kevin", "Njeri"),
    ]
    assert len(cooking_pairs("abcdefghijkl")) == 66, "twelve people make 66 pairs"
    assert cooking_pairs(["Halima"]) == []
