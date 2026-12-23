"""Day 9: Until It's Right."""


SORRY = "Please type a whole number from 0 to 12."


def test_came_right_the_first_time(run):
    for number in ["9", "0", "12"]:
        out = run("came.py", stdin=f"{number}\n").ok().out
        assert f"{number} members came." in out
        assert SORRY not in out, f"{number} is a good answer"


def test_came_asks_again(run):
    out = run("came.py", stdin="nine\n\n-5\n9\n").ok().out
    assert out.count(SORRY) == 3, "the test typed nine, then nothing, then -5: it should be refused three times"
    assert "9 members came." in out, "after three wrong answers, the test typed 9"


def test_came_refuses_impossible_numbers(run):
    out = run("came.py", stdin="90\n13\n12\n").ok().out
    assert out.count(SORRY) == 2, "90 and 13 are more than 12"
    assert "12 members came." in out


def test_goal(run):
    for goal, meetings in [(10000, 20), (9800, 20), (1500, 3), (1501, 4), (0, 0)]:
        out = run("goal.py", stdin=f"{goal}\n").ok().out
        assert f"That takes {meetings} meetings." in out, f"with a goal of {goal}"


def test_fix_me(run, change):
    assert run("fix_me.py", timeout=3).ok().lines == ["Paid back in 3 months."]
    change("fix_me.py", "owed", 16500)
    assert run("fix_me.py", timeout=3).ok().lines == ["Paid back in 5 months."], "with a debt of 16500"


def test_kata_the_open_box(run):
    assert "3 payments, KES 1,250" in run("kata.py", stdin="500\n500\n250\ndone\n").ok().out
    assert "0 payments, KES 0" in run("kata.py", stdin="done\n").ok().out, "when done is typed at once"


def test_kata_refuses_what_is_not_a_number(run):
    out = run("kata.py", stdin="500\nabc\n\n200\ndone\n").ok().out
    assert out.count("I don't understand that.") == 2, "the test typed abc, and then nothing"
    assert "2 payments, KES 700" in out, "wrong answers don't count as payments"
