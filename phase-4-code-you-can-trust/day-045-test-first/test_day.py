"""Day 45: Test First.

Your tests are tested too: they run against the right code, and then against code with a mistake put in on purpose.
"""


import pytest


def test_decide(load):
    decide = load("votes.py").decide
    assert decide(12, 12, 12) == "passed"
    assert decide(12, 8, 5) == "passed", "8 of 12 is two thirds, and 5 of 8 is more than half"
    assert decide(12, 8, 4) == "not passed", "half isn't more than half"
    assert decide(12, 7, 7) == "too few present"
    assert decide(11, 7, 7) == "too few present", "two thirds of 11 is a bit more than 7"
    assert decide(10, 7, 4) == "passed"
    assert decide(12, 9, 5) == "passed", "5 of 9 is more than half"
    for numbers in [(12, 9, 10), (12, 13, 8), (12, 10, -1)]:
        with pytest.raises(ValueError):
            decide(*numbers)


def test_your_tests_of_the_votes(check_their_tests):
    check_their_tests("test_votes.py", "votes.py", {
        "8 of 12 members count as too few": ("present * 3 < members * 2", "present * 3 <= members * 2"),
        "7 of 12 members count as enough": ("present * 3 < members * 2", "(present + 1) * 3 < members * 2"),
        "nobody counts who's present": ("present * 3 < members * 2", "False"),
        "exactly half is enough to agree": ("agree * 2 > present", "agree * 2 >= present"),
        "more than half of ALL members must agree": ("agree * 2 > present", "agree * 2 > members"),
        "more members may agree than are present": ("agree <= present <= members", "agree and present <= members"),
        "more members may be present than the group has": ("present <= members:", "present:"),
    })  # fmt: skip


def test_the_rota_starts_again(load):
    next_host = load("rota.py").next_host
    assert next_host(["Halima", "Kevin", "Njeri"], "Kevin") == "Njeri"
    assert next_host(["Halima", "Kevin", "Njeri"], "Njeri") == "Halima"
    assert next_host(["Halima"], "Halima") == "Halima"


def test_your_test_of_the_rota(check_their_tests):
    check_their_tests("test_rota.py", "rota.py", {
        "after the last name, it crashes (the mistake you were given)": (" % len(hosts)", ""),
        "after the last name, it's the last name again": (
            "hosts[(hosts.index(last) + 1) % len(hosts)]", "hosts[min(hosts.index(last) + 1, len(hosts) - 1)]",
        ),
    })  # fmt: skip


def test_kata_make_it_green(load):
    short_name = load("kata.py").short_name
    assert short_name("Halima Yusuf") == "Halima Y."
    assert short_name("Musa Ali Hassan") == "Musa H."
    assert short_name("  Kevin   Mutua ") == "Kevin M."
    assert short_name("njeri kamau") == "njeri K."
    assert short_name("Zawadi") == "Zawadi"
    assert short_name(" Zawadi ") == "Zawadi"
    assert short_name("") == ""
