"""Day 29: Write It Down."""

import builtins


def test_fix_me(run):
    wanted = ["1. Contributions", "2. Halima's loan", "3. The welfare fund"]
    assert run("fix_me.py").ok().lines == wanted, "the file must hold all three points"


def test_save_lines(load, work):
    save_lines = load("notes.py").save_lines
    save_lines("new.txt", ["Halima: KES 500", "Baraka: the café"])
    assert (work / "new.txt").read_text(encoding="utf-8") == "Halima: KES 500\nBaraka: the café\n"
    save_lines("new.txt", ["Only this"])
    assert (work / "new.txt").read_text(encoding="utf-8") == "Only this\n", "the old lines should be gone"


def test_read_lines(load, work):
    read_lines = load("notes.py").read_lines
    (work / "new.txt").write_text("Halima\n\n  Kevin\nthe café", encoding="utf-8")
    assert read_lines("new.txt") == ["Halima", "", "  Kevin", "the café"], "take off only the line ends"


def test_add_line(load, work):
    add_line = load("notes.py").add_line
    (work / "new.txt").write_text("Halima\n", encoding="utf-8")
    add_line("new.txt", "Kevin")
    add_line("new.txt", "Njeri")
    assert (work / "new.txt").read_text(encoding="utf-8") == "Halima\nKevin\nNjeri\n"
    add_line("empty.txt", "First")
    assert (work / "empty.txt").read_text(encoding="utf-8") == "First\n", "it should make the file if there's none"


def test_every_open_names_its_encoding(load, monkeypatch):
    notes = load("notes.py")
    encodings = []
    real_open = builtins.open

    def watched_open(*args, **named):
        encodings.append(named.get("encoding"))
        return real_open(*args, **named)

    monkeypatch.setattr(builtins, "open", watched_open)
    notes.save_lines("new.txt", ["Halima"])
    notes.add_line("new.txt", "Kevin")
    notes.read_lines("new.txt")
    monkeypatch.undo()
    assert len(encodings) >= 3, "each of the three functions should open the file"
    assert set(encodings) == {"utf-8"}, 'write encoding="utf-8" in every open()'


def test_kata_who_said_most(load, work):
    count_speakers = load("kata.py").count_speakers
    assert count_speakers("minutes.txt") == {"Mama Atieno": 1, "Halima": 2, "Mzee Ouma": 1, "Kevin": 1, "Baraka": 1}
    (work / "short.txt").write_text("Minutes\nKevin: one thing: tea\n", encoding="utf-8")
    assert count_speakers("short.txt") == {"Kevin": 1}
