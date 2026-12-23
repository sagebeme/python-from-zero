"""Day 4: Count the Money."""



def test_box(run, change):
    assert run("box.py").ok().lines == ["Contributions: KES 6,000", "Fines: KES 100", "Total: KES 6,100"]
    change("box.py", "late", 3)
    assert run("box.py").ok().lines[1:] == ["Fines: KES 150", "Total: KES 6,150"], "with 3 late members, not 2"


def test_share(run):
    assert run("share.py").ok().lines == ["Each member gets KES 833", "Left in the box: KES 4"]


def test_share_another_pot(run, change):
    change("share.py", "pot", 24000)
    assert run("share.py").ok().lines == ["Each member gets KES 2,000", "Left in the box: KES 0"], "with a pot of 24000"


def test_fix_me(run, change):
    assert run("fix_me.py").ok().lines == ["Average: KES 500"]
    change("fix_me.py", "first", 200)
    assert run("fix_me.py").ok().lines == ["Average: KES 400"], "the average of 200, 600 and 400"


def test_kata_notes_from_the_bank(run, change):
    assert run("kata.py").ok().lines == ["1000 notes: 3", "500 notes: 1", "200 notes: 1", "Left over: KES 80"]
    change("kata.py", "amount", 12450)
    assert run("kata.py").ok().lines == ["1000 notes: 12", "500 notes: 0", "200 notes: 2", "Left over: KES 50"], (
        "with an amount of 12450"
    )
