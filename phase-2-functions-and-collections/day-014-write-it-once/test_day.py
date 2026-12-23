"""Day 14: Write It Once."""


def printed_by(capsys, function, *args):
    """The lines a function prints. What the file printed while it was being opened is thrown away first."""
    capsys.readouterr()
    function(*args)
    return capsys.readouterr().out.splitlines()


def test_welcome(load, capsys):
    module = load("receipt.py")
    assert hasattr(module, "welcome"), "receipt.py has no function called welcome yet"
    assert printed_by(capsys, module.welcome) == ["Karibu Umoja!", "The meeting starts at 2 pm."]


def test_receipt(load, capsys):
    receipt = load("receipt.py").receipt
    assert printed_by(capsys, receipt, "Halima", 1500) == ["RECEIPT", "Name: Halima", "Paid: KES 1,500", "Asante!"]
    lines = printed_by(capsys, receipt, "Kevin", 500)
    assert lines == ["RECEIPT", "Name: Kevin", "Paid: KES 500", "Asante!"], "use the parameters, not a fixed name"


def test_fix_me(run):
    assert run("fix_me.py").ok().lines == ["Karibu!", "Tea is ready.", "Asante!"]


def test_kata_in_a_frame(load, capsys):
    box = load("kata.py").box
    assert printed_by(capsys, box, "KARIBU") == ["+--------+", "| KARIBU |", "+--------+"]
    assert printed_by(capsys, box, "Hi") == ["+----+", "| Hi |", "+----+"], "the frame must fit a short text too"
    assert printed_by(capsys, box, "") == ["+--+", "|  |", "+--+"], "an empty text still gets a frame"
