"""Day 3: Words and Sentences."""


def test_invitation(run):
    assert run("invitation.py").ok().lines == [
        "Dear Halima,",
        "the next meeting is on 9 January 2027 at Mama Atieno's house.",
    ]


def test_invitation_for_somebody_else(run, change):
    change("invitation.py", "name", '"Baraka"')
    change("invitation.py", "place", '"the church hall"')
    assert run("invitation.py").ok().lines == [
        "Dear Baraka,",
        "the next meeting is on 9 January 2027 at the church hall.",
    ], "the test changed name and place, and the letter should have changed with them"


def test_heading(run, change):
    assert run("heading.py").ok().lines == ["UMOJA SAVINGS GROUP", "=" * 19]
    change("heading.py", "title", '"Welfare"')
    assert run("heading.py").ok().lines == ["WELFARE", "=" * 7], "the line should be as long as any title"


def test_fix_me(run):
    assert run("fix_me.py").ok().lines == ["KEVIN, please pay 50 shillings."]


def test_kata_badge_for_anybody(run, change):
    assert run("kata.py").ok().lines == ["+" + "-" * 13 + "+", "| MAMA ATIENO |", "+" + "-" * 13 + "+"]
    change("kata.py", "name", '"Musa"')
    assert run("kata.py").ok().lines == ["+------+", "| MUSA |", "+------+"], "the badge should fit a short name too"
