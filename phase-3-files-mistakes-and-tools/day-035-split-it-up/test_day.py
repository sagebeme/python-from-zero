"""Day 35: Split It Up."""

import ast


def functions_in(path):
    return {node.name for node in ast.parse(path.read_text(encoding="utf-8")).body if isinstance(node, ast.FunctionDef)}


def test_money(load, capsys):
    money = load("umoja/money.py")
    assert money.kes(12500) == "KES 12,500"
    assert money.share(10000, 3) == (3333, 1)
    assert capsys.readouterr().out == "", "a module should print nothing when it's imported"


def test_people(load, capsys):
    people = load("umoja/people.py")
    assert people.first_name("Halima Yusuf") == "Halima"
    assert people.phone_of("Kevin Mutua") == "0700000104"
    assert people.phone_of("Musa Hassan") is None
    assert capsys.readouterr().out == "", "a module should print nothing when it's imported"


def test_main_prints_the_same_as_before(run):
    lines = run("main.py").ok().lines
    assert lines == [
        "Halima (0700000105) gets KES 3,333",
        "Kevin (0700000104) gets KES 3,333",
        "Njeri (0700000103) gets KES 3,333",
        "Left in the box: KES 1",
    ]


def test_main_is_quiet_when_imported(load, capsys):
    main = load("main.py")
    assert capsys.readouterr().out == "", 'call main() only under if __name__ == "__main__":'
    main.main()
    assert "Left in the box: KES 1" in capsys.readouterr().out


def test_main_borrows_its_functions(work):
    found = functions_in(work / "main.py")
    tree = ast.parse((work / "main.py").read_text(encoding="utf-8"))
    imported = {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
    imported |= {name.name for node in ast.walk(tree) if isinstance(node, ast.Import) for name in node.names}
    assert found == {"main"}, "import kes, share and the others instead of copying them into main.py"
    assert any(str(name).startswith("umoja") for name in imported), "main.py doesn't import anything from umoja yet"


def test_kata_run_or_borrowed(load, run, capsys):
    kata = load("kata.py")
    assert capsys.readouterr().out == "", "it printed something when it was imported"
    assert kata.countdown(4) == [4, 3, 2, 1]
    assert kata.countdown(0) == []
    assert run("kata.py").ok().lines == ["3", "2", "1", "The meeting starts!"]
