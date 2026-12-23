"""Day 32: Save the Whole Book."""

import json

import pytest

HALIMA = {"Halima": {"phone": "0700000105", "savings": 9500}}


def test_load_book(load):
    book = load("book.py").load_book("book.json")
    assert book["Halima"] == {"phone": "0700000105", "savings": 9500}
    assert list(book) == ["Halima", "Kevin"]


def test_load_book_without_a_file(load, work):
    assert load("book.py").load_book("not_yet.json") == {}, "no file yet means an empty book, not None"


def test_save_book(load, work):
    save_book = load("book.py").save_book
    save_book("new.json", HALIMA)
    assert json.loads((work / "new.json").read_text(encoding="utf-8")) == HALIMA
    save_book("new.json", {})
    assert json.loads((work / "new.json").read_text(encoding="utf-8")) == {}


def test_a_failed_save_keeps_the_old_book(load, work):
    before = (work / "book.json").read_text(encoding="utf-8")
    with pytest.raises(TypeError):  # JSON has no sets, so this save fails halfway
        load("book.py").save_book("book.json", {"Halima": 500, "Kevin": {1, 2}})
    after = (work / "book.json").read_text(encoding="utf-8")
    assert after == before, "the save went wrong, and now the old book is spoiled too"


def test_a_new_file_takes_the_old_ones_place(load, work):
    old = (work / "book.json").stat().st_ino  # the number the computer knows this file by
    load("book.py").save_book("book.json", HALIMA)
    assert (work / "book.json").stat().st_ino != old, "write to a second file, and then use replace"
    names = sorted(path.name for path in work.glob("*book.json*"))
    assert names == ["book.json"], "the second file should be gone after the save"


def test_record_payment(load, work):
    record_payment = load("book.py").record_payment
    assert record_payment("book.json", "Kevin", 500) == 6500
    assert record_payment("book.json", "Kevin", 500) == 7000
    saved = json.loads((work / "book.json").read_text(encoding="utf-8"))
    assert saved["Kevin"]["savings"] == 7000, "the new savings must be in the file"
    assert saved["Halima"]["savings"] == 9500


def test_kata_numbers_again(load):
    number_keys = load("kata.py").number_keys
    old = {"1": "Atieno", "12": "Musa"}
    assert number_keys(old) == {1: "Atieno", 12: "Musa"}
    assert old == {"1": "Atieno", "12": "Musa"}, "the old dictionary has changed"
    assert number_keys({}) == {}
