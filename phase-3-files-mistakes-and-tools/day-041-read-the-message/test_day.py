"""Day 41: Read the Message."""

from datetime import datetime

import pytest

MESSAGE = (
    "TLC4K7QX2M Confirmed. You have received Ksh500.00 from HALIMA YUSUF 0700000105 on 12/12/26 at 1:41 PM. "
    "New M-PESA balance is Ksh23,400.00."
)


def test_fix_me(run, work):
    assert "breakpoint()" not in (work / "fix_me.py").read_text(encoding="utf-8").split("import re", 1)[1], (
        "take the breakpoint() out again when you've found the mistake"
    )
    assert run("fix_me.py").ok().lines == ["Total: KES 2,700"]


def test_read_message(load):
    assert load("messages.py").read_message(MESSAGE) == {
        "code": "TLC4K7QX2M",
        "amount": 500,
        "name": "Halima Yusuf",
        "phone": "0700000105",
        "when": datetime(2026, 12, 12, 13, 41),
    }


def test_read_message_other_shapes(load):
    read_message = load("messages.py").read_message
    big = MESSAGE.replace("Ksh500.00", "Ksh1,234,500.00").replace("HALIMA YUSUF", "MARY ANNE O'BRIEN")
    found = read_message(big + "\n")
    assert found["amount"] == 1234500
    assert found["name"].lower() == "mary anne o'brien", "a name can have three words, or a mark in it"
    morning = read_message(MESSAGE.replace("1:41 PM", "12:05 AM"))
    assert morning["when"] == datetime(2026, 12, 12, 0, 5), "12:05 AM is five past midnight. %I and %p know that"


def test_read_message_refuses_the_rest(load):
    read_message = load("messages.py").read_message
    assert read_message(MESSAGE) is not None
    for text in (
        "",
        "I sent the 500, Kevin",
        MESSAGE.replace("You have received", "You have sent"),
        MESSAGE.replace("500.00", "500.50"),
        MESSAGE.replace("0700000105", "07000105"),
        "Fwd: " + MESSAGE,
        MESSAGE + " Win a phone!",
    ):
        assert read_message(text) is None, f"this isn't a message we accept: {text}"


def test_read_message_impossible_date(load):
    with pytest.raises(ValueError):
        load("messages.py").read_message(MESSAGE.replace("12/12/26", "31/02/27"))


def test_find_codes(load):
    find_codes = load("messages.py").find_codes
    text = "Kevin sent TLC4K7QX2M and TLC9P1WZ8B, from 0700000104. TLC1 is too short, TLC4K7QX2MAB too long."
    assert find_codes(text) == ["TLC4K7QX2M", "TLC9P1WZ8B"], "a phone number has 10 digits too, but no capital in front"
    assert find_codes("nothing here") == []


def test_hide_phones(load):
    hide_phones = load("messages.py").hide_phones
    assert hide_phones("0700000105 and 0700000104") == "0700***105 and 0700***104"
    assert hide_phones("receipt 07000001051234") == "receipt 07000001051234", "a longer number isn't a phone number"


def test_kata_is_it_a_phone_number(load):
    is_phone = load("kata.py").is_phone
    assert is_phone("0700000105") is True
    assert is_phone("0110000105") is True
    for text in ("0200000105", "070000010", "07000001055", "0700 000105", "call 0700000105", "0700000105\n", ""):
        assert is_phone(text) is False, f"{text!r} isn't a phone number"
