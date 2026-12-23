"""Day 30: Where Is That File?"""

from pathlib import Path


def test_where(run, work):
    assert run("where.py").ok().lines == [
        f"I am in: {work.name}",
        "papers: folder",
        "papers/shopping.txt: file",
        "papers/2025: missing",
        "shopping.txt: missing",
    ]


def test_minutes_path(load, work):
    minutes_path = load("archive.py").minutes_path
    assert minutes_path("papers", 2026, 12) == Path("papers/2026/2026-12.txt")
    assert minutes_path(Path("papers"), 2027, 3) == Path("papers/2027/2027-03.txt"), "March is 03, with two digits"
    minutes_path("nowhere", 2027, 3)
    assert not (work / "nowhere").exists(), "minutes_path should only make the path, not the folder"


def test_save_minutes(load, work):
    save_minutes = load("archive.py").save_minutes
    path = save_minutes("new/papers", 2027, 2, "Tea at the café.")
    assert path == Path("new/papers/2027/2027-02.txt")
    assert (work / path).read_text(encoding="utf-8") == "Tea at the café."
    save_minutes("new/papers", 2027, 3, "The folder is already there now.")
    assert (work / "new/papers/2027/2027-03.txt").is_file()


def test_text_files(load, work):
    text_files = load("archive.py").text_files
    assert text_files("papers") == ["2026-11.txt", "2026-12.txt", "2027-01.txt", "shopping.txt"]
    (work / "papers" / "photo.jpg").write_bytes(b"")
    assert "photo.jpg" not in text_files("papers"), "only .txt files"
    (work / "empty").mkdir()
    assert text_files("empty") == []


def test_kata_the_second_copy(load, work):
    backup_path = load("kata.py").backup_path
    assert backup_path("papers/box.txt") == Path("papers/box-backup.txt")
    assert backup_path(Path("members.2026.csv")) == Path("members.2026-backup.csv")
    assert backup_path("notes") == Path("notes-backup"), "a file without an ending"
