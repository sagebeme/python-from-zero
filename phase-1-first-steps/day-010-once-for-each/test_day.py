"""Day 10: Once for Each."""


def test_plan(run):
    out = run("plan.py", stdin="3\n").ok().out
    for line in ["Month 1: KES 500", "Month 2: KES 1,000", "Month 3: KES 1,500"]:
        assert line in out
    assert out.count("Month ") == 3, "for 3 months there should be three lines, from Month 1 to Month 3"


def test_plan_for_a_year(run):
    out = run("plan.py", stdin="12\n").ok().out
    assert "Month 12: KES 6,000" in out, "the last month is missing. Where does range stop?"
    assert "Month 13" not in out


def test_payments(run):
    out = run("payments.py", stdin="3\n500\n550\n500\n").ok().out
    assert "Total: KES 1,550" in out
    assert "Payment 1:" in out and "Payment 3:" in out, "the question should have the payment's number in it"
    assert out.count("Total:") == 1, "print the total once, after the loop"


def test_payments_edges(run):
    assert "Total: KES 500" in run("payments.py", stdin="1\n500\n").ok().out, "with one payment"
    assert "Total: KES 0" in run("payments.py", stdin="0\n").ok().out, "with no payments"


def test_fix_me(run):
    assert "Fines: KES 200" in run("fix_me.py", stdin="50\n100\n50\n").ok().out


def test_kata_count_the_vowels(run, change):
    assert run("kata.py").ok().lines == ["7 vowels"]
    change("kata.py", "text", '"Otieno Ochieng"')
    assert run("kata.py").ok().lines == ["7 vowels"], "Otieno Ochieng has 7: O i e o, and O i e"
    change("kata.py", "text", '"Hmm"')
    assert run("kata.py").ok().lines == ["0 vowels"], "Hmm has none"
