"""Day 8: This and That."""

PAYMENT = (
    "TLC4K7QX2M Confirmed. You have received Ksh500.00 from HALIMA YUSUF 0700000105 on 12/12/26 at 1:41 PM. "
    "New M-PESA balance is Ksh23,400.00."
)


def test_loan_approved(run):
    assert "Loan approved." in run("loan.py", stdin="3000\n9000\nno\n").ok().out, "exactly three times, and no loan"


def test_loan_refused(run):
    for typed, why in [
        ("3000\n9001\nno\n", "9001 is more than three times 3000"),
        ("3000\n9000\nyes\n", "enough savings, but there's another loan"),
        ("3000\n9001\nyes\n", "too much, and another loan"),
    ]:
        out = run("loan.py", stdin=typed).ok().out
        assert "Loan refused." in out, why
        assert "approved" not in out, why


def test_vote(run):
    for present, agree, wanted in [
        (7, 7, "Not enough members present."),
        (8, 5, "The group agrees."),
        (8, 4, "The group doesn't agree."),
        (9, 5, "The group agrees."),
        (12, 6, "The group doesn't agree."),
        (12, 7, "The group agrees."),
    ]:
        out = run("vote.py", stdin=f"{present}\n{agree}\n").ok().out
        assert wanted in out, f"{present} are present and {agree} agree"


def test_message_is_a_payment(run):
    assert "This looks like a payment." in run("message.py", stdin=PAYMENT + "\n").ok().out
    assert "This looks like a payment." in run("message.py", stdin=PAYMENT.upper() + "\n").ok().out, (
        "the same message, all in capitals"
    )


def test_message_is_not_a_payment(run):
    for message in ["Karibu to the meeting", "Confirmed. Ksh500.00 sent to ZAWADI ALI", "Have you received my letter?"]:
        assert "This isn't a payment." in run("message.py", stdin=message + "\n").ok().out, f"for: {message}"


def test_fix_me(run):
    assert "No fine." in run("fix_me.py", stdin="yes\n").ok().out
    assert "No fine." in run("fix_me.py", stdin="y\n").ok().out
    out = run("fix_me.py", stdin="no\n").ok().out
    assert "Fine: KES 100" in out, "for the answer no"


def test_kata_the_29th_of_february(run):
    for year in [2028, 2024, 2000, 2400]:
        assert f"{year} has a 29 February." in run("kata.py", stdin=f"{year}\n").ok().out
    for year in [2027, 2026, 1900, 2100]:
        assert f"{year} has no 29 February." in run("kata.py", stdin=f"{year}\n").ok().out
