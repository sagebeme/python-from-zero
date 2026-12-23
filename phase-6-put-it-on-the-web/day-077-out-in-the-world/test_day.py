"""Day 77: Out in the World."""

import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

GOOD_FILES = {
    "requirements.txt": "# what the host installs\nfastapi==0.168.4\n\nuvicorn==0.58.0\n",
    ".gitignore": "# never in Git\n.env\n*.db\n",
}


@pytest.fixture
def start(load, monkeypatch):
    def start(**env):
        for name in ("UMOJA_DATABASE", "UMOJA_HTTPS"):
            monkeypatch.delenv(name, raising=False)
        for name, value in env.items():
            monkeypatch.setenv(name, value)
        return load("app.py")

    return start


def test_health(start):
    response = TestClient(start().app).get("/health")
    assert (response.status_code, response.json()) == (200, {"status": "ok"})


def test_health_without_a_database(start, monkeypatch):
    app = start()
    monkeypatch.setattr(app.database, "DATABASE", "empty.db")  # a new file, without tables
    response = TestClient(app.app).get("/health")
    assert (response.status_code, response.json()) == (503, {"status": "no database"})


def test_docs_only_on_your_own_laptop(start):
    laptop = TestClient(start().app)
    assert laptop.get("/docs").status_code == 200
    out = TestClient(start(UMOJA_HTTPS="yes").app)
    assert [out.get(path).status_code for path in ("/docs", "/redoc", "/openapi.json")] == [404] * 3
    assert out.get("/").status_code == 200


@pytest.fixture
def check(load, tmp_path):
    """Check a website with good files and settings, except for what the test changes. None takes something away."""
    checklist = load("checklist.py")
    good_env = {
        "UMOJA_SECRET_KEY": "a-key-for-tests-only-0123456789abcdef",
        "UMOJA_HTTPS": "yes",
        "UMOJA_DATABASE": str(tmp_path / "umoja.db"),
    }

    def check(files=None, **env):
        folder = tmp_path / "website"
        folder.mkdir()
        for name, text in {**GOOD_FILES, **(files or {})}.items():
            if text is not None:
                (folder / name).write_text(text, encoding="utf-8")
        settings = {name: value for name, value in {**good_env, **env}.items() if value is not None}
        return checklist.find_problems(folder, settings)

    return check


def test_nothing_wrong(check):
    assert check() == []


def test_versions_must_be_fixed(check):
    assert check({"requirements.txt": "fastapi\nuvicorn==0.58.0\njinja2>=3\n"}) == [
        "requirements.txt: fastapi has no fixed version.",
        "requirements.txt: jinja2>=3 has no fixed version.",
    ]


@pytest.mark.parametrize("text", [None, "", "# nothing here\n\n"])
def test_no_requirements(check, text):
    assert check({"requirements.txt": text}) == ["requirements.txt is missing or empty."]


def test_gitignore(check):
    assert check({".gitignore": "# .env\n*.db\n"}) == [".gitignore doesn't mention .env."], "a comment ignores nothing"


def test_no_gitignore(check):
    assert check({".gitignore": None}) == [".gitignore doesn't mention .env.", ".gitignore doesn't mention *.db."]


@pytest.mark.parametrize(
    ("name", "value", "problem"),
    [
        ("UMOJA_SECRET_KEY", None, "UMOJA_SECRET_KEY is missing or too short."),
        ("UMOJA_SECRET_KEY", "short", "UMOJA_SECRET_KEY is missing or too short."),
        ("UMOJA_HTTPS", None, "UMOJA_HTTPS isn't yes."),
        ("UMOJA_HTTPS", "no", "UMOJA_HTTPS isn't yes."),
        ("UMOJA_DATABASE", None, "UMOJA_DATABASE isn't a full path."),
        ("UMOJA_DATABASE", "umoja.db", "UMOJA_DATABASE isn't a full path."),
    ],
)
def test_settings(check, name, value, problem):
    assert check(**{name: value}) == [problem]


def test_your_own_files_are_ready(run, tmp_path):
    env = {"UMOJA_SECRET_KEY": "k" * 32, "UMOJA_HTTPS": "yes", "UMOJA_DATABASE": str(tmp_path / "umoja.db")}
    result = run("checklist.py", **env)
    assert result.lines == ["Ready."], "mend requirements.txt and .gitignore, until the checklist is happy"
    assert result.code == 0
    assert run("checklist.py", **{**env, "UMOJA_HTTPS": "no"}).code == 1


def test_kata_back_up(load, work):
    back_up = load("kata.py").back_up
    with closing(sqlite3.connect("book.db")) as db:
        db.execute("CREATE TABLE payments (amount INTEGER)")
        db.execute("INSERT INTO payments VALUES (500)")
        db.commit()
        db.execute("INSERT INTO payments VALUES (999)")  # half-way: this one isn't committed
        copy = back_up(Path("book.db"), Path("copies") / "2026", date(2026, 12, 24))
        assert copy == Path("copies") / "2026" / "umoja-2026-12-24.db"
        back_up(Path("book.db"), Path("copies") / "2026", date(2026, 12, 24))  # twice on one day is fine
    with closing(sqlite3.connect(copy)) as db:
        assert db.execute("SELECT amount FROM payments").fetchall() == [(500,)]
