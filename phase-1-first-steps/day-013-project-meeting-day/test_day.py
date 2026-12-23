"""Day 13: Project: Meeting Day."""


def meeting(run, *typed):
    """Play a meeting: type these answers, and give back what was shown, with every row of spaces made into one."""
    out = run("meeting.py", stdin="".join(f"{answer}\n" for answer in typed)).ok().out
    return " ".join(out.split())


THREE_MEMBERS = ["Halima", "yes", "no", "Kevin", "no", "yes", "Musa", "yes", "no"]


def test_cash(run):
    out = run("cash.py", stdin="1050\n").ok().out
    assert "Cash: KES 1,050" in out
    assert "Please type" not in out, "1050 is a good answer"


def test_cash_asks_again(run):
    out = run("cash.py", stdin="abc\n\n-50\n0\n").ok().out
    assert out.count("Please type a whole number.") == 3, "the test typed abc, then nothing, then -50"
    assert "Cash: KES 0" in out


def test_meeting_summary(run):
    out = meeting(run, 3, *THREE_MEMBERS, 1000)
    for line in [
        "Came: 3 of 12",
        "Contributions: KES 1,000",
        "Late fines: KES 50",
        "Total: KES 1,050",
        "Cash in the box: KES 1,000",
        "Still to pay: Kevin",
        "KES 50 is missing.",
    ]:
        assert line in out, "Halima and Musa paid, Kevin didn't and was late, and the box holds 1000"


def test_meeting_compares_the_cash(run):
    assert "The cash is right." in meeting(run, 3, *THREE_MEMBERS, 1050)
    out = meeting(run, 3, *THREE_MEMBERS, 1250)
    assert "KES 200 too much." in out, "1050 was collected, and the box holds 1250"
    assert "missing" not in out


def test_meeting_refuses_impossible_numbers(run):
    out = meeting(run, "abc", "-1", "13", "", 1, "Zawadi", "yes", "no", 500)
    assert out.count("Please type a whole number from 0 to 12.") == 4, "the test typed abc, -1, 13 and then nothing"
    assert "Came: 1 of 12" in out
    assert "Contributions: KES 500" in out


def test_meeting_wants_yes_or_no(run):
    out = meeting(run, 1, "Kevin", "maybe", "YES", "abc", "", "no", 500)
    assert out.count("Please type yes or no.") == 3, "the test typed maybe for paid, and abc and nothing for late"
    assert "Contributions: KES 500" in out, "YES in capitals is a yes"
    assert "Late fines: KES 0" in out


def test_meeting_wants_a_number_for_the_cash(run):
    out = meeting(run, 1, "Njeri", "yes", "yes", "abc", "550")
    assert "Please type a whole number." in out, "the test typed abc for the cash"
    assert "The cash is right." in out


def test_meeting_two_who_did_not_pay(run):
    out = meeting(run, 3, "Kevin", "no", "no", "Halima", "yes", "no", "Baraka", "no", "no", 500)
    assert "Still to pay: Kevin, Baraka The cash is right." in out


def test_meeting_where_nobody_came(run):
    out = meeting(run, 0, 0)
    assert "Came: 0 of 12" in out
    assert "Total: KES 0" in out
    assert "Still to pay: nobody" in out


def test_meeting_with_everybody(run):
    answers = []
    for number in range(1, 13):
        answers += [f"Member{number}", "yes", "yes"]
    out = meeting(run, 12, *answers, 6600)
    assert "Contributions: KES 6,000" in out
    assert "Late fines: KES 600" in out
    assert "The cash is right." in out


def test_kata_dots_to_the_edge(run, change):
    assert run("kata.py").ok().lines == ["Halima...............KES 1,500"]
    change("kata.py", "name", '"Mama Atieno"')
    change("kata.py", "amount", 50)
    assert run("kata.py").ok().lines == ["Mama Atieno.............KES 50"], "with another name and amount"
