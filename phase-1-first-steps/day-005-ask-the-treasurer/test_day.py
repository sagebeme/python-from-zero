"""Day 5: Ask the Treasurer.

`stdin` is what the test types: one answer on each line.
"""


def test_greet(run):
    assert "Karibu, Halima!" in run("greet.py", stdin="Halima\n").ok().out
    assert "Karibu, Mzee Ouma!" in run("greet.py", stdin="Mzee Ouma\n").ok().out


def test_collect(run):
    assert "We collect KES 4,600" in run("collect.py", stdin="9\n2\n").ok().out, "9 came, and 2 of them were late"
    assert "We collect KES 6,000" in run("collect.py", stdin="12\n0\n").ok().out, "12 came, and nobody was late"


def test_loan(run):
    out = run("loan.py", stdin="1000\n").ok().out
    assert "Interest: KES 100" in out
    assert "To pay back: KES 1,100" in out
    assert "Each month: KES 366" in out
    assert "Left over for the last month: KES 2" in out


def test_loan_of_9000(run):
    out = run("loan.py", stdin="9000\n").ok().out
    assert "Interest: KES 900" in out
    assert "To pay back: KES 9,900" in out
    assert "Each month: KES 3,300" in out
    assert "Left over for the last month: KES 0" in out


def test_fix_me(run):
    assert "Halima paid KES 700" in run("fix_me.py", stdin="500\n200\n").ok().out


def test_kata_how_late_is_that(run):
    assert "2 hours and 15 minutes" in run("kata.py", stdin="135\n").ok().out
    assert "0 hours and 45 minutes" in run("kata.py", stdin="45\n").ok().out
    assert "2 hours and 0 minutes" in run("kata.py", stdin="120\n").ok().out
