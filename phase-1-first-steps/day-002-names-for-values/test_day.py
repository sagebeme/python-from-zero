"""Day 2: Names for Values."""


def test_trace(load):
    trace = load("tracing.py")
    assert trace.cash_after_line_3 == 800, "line 3 takes 200 away from 1000"
    assert trace.cash_after_line_4 == 800, "line 4 changes spent. Does it change cash?"
    assert trace.left_after_line_6 == 500, "line 5 uses what cash and spent hold at that moment"
    assert trace.cash_after_line_6 == 1300, "line 6 adds 500 to what cash held after line 3"


def test_meeting(run):
    assert run("meeting.py").ok().lines == ["Umoja Savings Group", "Members: 12", "We expect: 6000"]


def test_meeting_uses_the_names(run, change):
    change("meeting.py", "members", 10)
    assert run("meeting.py").ok().lines == ["Umoja Savings Group", "Members: 10", "We expect: 5000"], (
        "the test changed members to 10, and the printed lines should have changed with it"
    )


def test_fix_me(run, change):
    assert run("fix_me.py").ok().lines == ["In the box: 6050"]
    change("fix_me.py", "fine", 100)
    assert run("fix_me.py").ok().lines == ["In the box: 6100"], "use the name fine, not the number 50"


def test_kata_change_places(run, change):
    assert run("kata.py").ok().lines == ["January: Kevin", "February: Halima"]
    change("kata.py", "january", '"Musa"')
    assert run("kata.py").ok().lines == ["January: Kevin", "February: Musa"], (
        "the test put Musa in January. Use the variables, not the people's names"
    )
