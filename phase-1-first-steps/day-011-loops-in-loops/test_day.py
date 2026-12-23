"""Day 11: Loops in Loops."""


def rows_of(result):
    """The printed lines, with the spaces at the start kept and those at the end taken away."""
    return [line.rstrip() for line in result.ok().out.splitlines() if line.strip()]


def test_chairs(run, change):
    assert run("chairs.py").ok().lines == ["Row 1: [1][2][3][4]", "Row 2: [1][2][3][4]", "Row 3: [1][2][3][4]"]
    change("chairs.py", "rows", 2)
    change("chairs.py", "chairs", 5)
    assert run("chairs.py").ok().lines == ["Row 1: [1][2][3][4][5]", "Row 2: [1][2][3][4][5]"], (
        "the test asked for 2 rows of 5 chairs"
    )


def test_table(run):
    assert rows_of(run("table.py")) == [
        "        1       2       3",
        "1     500   1,000   1,500",
        "2   1,000   2,000   3,000",
        "3   1,500   3,000   4,500",
        "4   2,000   4,000   6,000",
    ], "every cell is 8 wide, and the first column is 1 wide"


def test_table_of_another_size(run, change):
    change("table.py", "members", 2)
    change("table.py", "months", 5)
    rows = [row.split() for row in rows_of(run("table.py"))]
    assert rows == [
        ["1", "2", "3", "4", "5"],
        ["1", "500", "1,000", "1,500", "2,000", "2,500"],
        ["2", "1,000", "2,000", "3,000", "4,000", "5,000"],
    ], "the test asked for 2 members and 5 months"


def test_fix_me(run):
    rows = [row.split() for row in rows_of(run("fix_me.py"))]
    assert rows == [["1", "2", "3", "4", "5"], ["2", "4", "6", "8", "10"], ["3", "6", "9", "12", "15"]]


def test_kata_everybody_shakes_hands(run, change):
    assert run("kata.py").ok().lines == [
        "1 and 2", "1 and 3", "1 and 4", "2 and 3", "2 and 4", "3 and 4", "6 handshakes",
    ]  # fmt: skip
    change("kata.py", "members", 12)
    assert run("kata.py").ok().lines[-1] == "66 handshakes", "with all 12 members"
