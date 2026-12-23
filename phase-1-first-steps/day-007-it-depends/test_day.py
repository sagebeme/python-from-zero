"""Day 7: It Depends."""


def test_late(run):
    assert "Fine: KES 50" in run("late.py", stdin="20\n").ok().out, "20 minutes late"
    assert "Fine: KES 50" in run("late.py", stdin="1\n").ok().out, "one minute late is late"
    out = run("late.py", stdin="0\n").ok().out
    assert "No fine. Thank you." in out, "0 minutes after 2 pm is on time"
    assert "KES 50" not in out, "somebody on time got a fine as well"


def test_loan_allowed(run):
    assert "Yes. You can borrow KES 5,000." in run("loan.py", stdin="3000\n5000\n").ok().out
    assert "Yes. You can borrow KES 9,000." in run("loan.py", stdin="3000\n9000\n").ok().out, (
        "savings of 3000 and a loan of 9000: exactly three times is still allowed"
    )


def test_loan_refused(run):
    out = run("loan.py", stdin="3000\n9001\n").ok().out
    assert "No. The most is KES 9,000." in out, "savings of 3000 and a loan of 9001"
    assert "Yes" not in out, "it said both yes and no"


def test_absence(run):
    for typed, wanted in [
        ("on time", "Fine: KES 0"),
        ("late", "Fine: KES 50"),
        ("absent", "Fine: KES 100"),
        ("asleep", "I don't know that word."),
    ]:
        out = run("absence.py", stdin=f"{typed}\n").ok().out
        assert wanted in out, f"for the answer {typed!r}"
        assert out.count("Fine:") <= 1, f"for the answer {typed!r} there was more than one fine"


def test_fix_me(run):
    for savings, wanted in [
        (12000, "A star"),
        (10000, "A star"),
        (5000, "A strong saver"),
        (1000, "A good start"),
        (999, "Karibu"),
    ]:
        assert wanted in run("fix_me.py", stdin=f"{savings}\n").ok().out, f"with savings of {savings}"


def test_kata_the_right_greeting(run):
    for hour, wanted in [(5, "asubuhi"), (11, "asubuhi"), (12, "mchana"), (15, "mchana"), (16, "jioni"), (18, "jioni"),
                         (19, "usiku"), (23, "usiku")]:  # fmt: skip
        out = run("kata.py", stdin=f"{hour}\n").ok().out
        assert f"Habari ya {wanted}" in out, f"at {hour} o'clock"
        assert out.count("Habari") == 1, f"at {hour} o'clock there was more than one greeting"
