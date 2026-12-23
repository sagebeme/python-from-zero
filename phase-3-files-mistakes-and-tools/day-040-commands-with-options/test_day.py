"""Day 40: Commands with Options."""


def test_fine(run):
    assert run("fine.py", "Kevin", "--late", "2", "--absent", "1").ok().lines == ["Kevin owes KES 200"]
    assert run("fine.py", "--late=30", "Musa").ok().lines == ["Musa owes KES 1,500"]
    assert run("fine.py", "Halima").ok().lines == ["Halima owes KES 0"], "without options, there's no fine"


def test_fine_unknown_member(run):
    result = run("fine.py", "Brian")
    assert result.code == 1, "the exit code should be 1"
    assert "Brian" in result.err, "say on sys.stderr who isn't a member"
    assert "Traceback" not in result.err
    assert result.out == "", "error messages belong on sys.stderr, not in the normal output"


def test_fine_wrong_command(run):
    for args in (["Kevin", "--late", "often"], ["Kevin", "--late", "-1"], []):
        result = run("fine.py", *args)
        assert result.code == 2, f"with {args}, argparse should end the program with 2"
        assert "usage:" in result.err


def test_fine_explains_itself(run):
    text = run("fine.py", "--help").ok().out
    assert "--late" in text and "--absent" in text


def test_check_good_file(run):
    result = run("check.py", "good.txt").ok()
    assert result.lines == ["Total: KES 1,700"]
    assert result.err == ""
    assert run("check.py", "good.txt", "--quiet").ok().lines == ["1700"]


def test_check_bad_lines(run):
    result = run("check.py", "payments.txt")
    assert result.lines == ["Total: KES 1,700"], "only the total belongs in the normal output"
    assert result.err.splitlines() == ["Line 3: five hundred", "Line 5: -20"]
    assert result.code == 1, "some lines were bad, so the exit code should be 1"


def test_check_missing_file(run):
    result = run("check.py", "box.txt")
    assert result.code == 1
    assert "box.txt" in result.err and "Traceback" not in result.err
    assert result.out == ""


def test_kata_two_languages(run):
    assert run("kata.py", "Halima").ok().lines == ["Karibu, Halima!"]
    assert run("kata.py", "Halima", "--language", "en").ok().lines == ["Welcome, Halima!"]
    assert run("kata.py", "Halima", "--language", "fr").code == 2, "use choices, so that argparse refuses the rest"
