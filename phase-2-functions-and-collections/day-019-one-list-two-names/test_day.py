"""Day 19: One List, Two Names."""


def test_fix_me(run):
    assert run("fix_me.py").ok().lines == [
        "Without Kevin: ['Halima', 'Njeri']",
        "Members: ['Halima', 'Kevin', 'Njeri']",
    ]


def test_without(load):
    without = load("lists.py").without
    names = ["Kevin", "Halima", "Kevin"]
    assert without(names, "Kevin") == ["Halima", "Kevin"]
    assert names == ["Kevin", "Halima", "Kevin"], "the list that was passed in has changed"


def test_add_all(load):
    add_all = load("lists.py").add_all
    names = ["Halima"]
    assert add_all(names, ["Kevin", "Njeri"]) is None
    assert names == ["Halima", "Kevin", "Njeri"]


def test_same_list(load):
    same_list = load("lists.py").same_list
    a = [500]
    assert same_list(a, a) is True
    assert same_list(a, a.copy()) is False


def test_kata_two_weeks(load):
    next_week = load("kata.py").next_week
    rota = ["Halima", "Kevin", "Njeri"]
    assert next_week(rota) == ["Kevin", "Njeri", "Halima"]
    assert rota == ["Halima", "Kevin", "Njeri"], "this week's list has changed"
    assert next_week([]) == []
    assert next_week(["Kevin", "Halima", "Kevin"]) == ["Halima", "Kevin", "Kevin"]
