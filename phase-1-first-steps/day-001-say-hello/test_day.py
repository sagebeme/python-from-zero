"""Day 1: Say Hello."""


def test_hello(run):
    assert run("hello.py").ok().out == "Karibu Umoja!\n"


def test_meeting(run):
    assert run("meeting.py").ok().lines == [
        "Umoja Savings Group",
        "Next meeting: 9 January 2027",
        "Bring 500 shillings",
    ]


def test_fix_me(run):
    assert run("fix_me.py").ok().lines == ["Asante!", "See you next month."]


def test_kata_name_badge(run):
    assert run("kata.py").ok().out.rstrip().splitlines() == ["=" * 20, "    MAMA ATIENO", "=" * 20]
