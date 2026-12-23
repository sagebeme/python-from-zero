"""Day 87: Confident and Wrong."""

import json

import openai
import pytest

TEXT = (
    "Fwd: TLC8N3RW5D Confirmed. You have received Ksh1,000.00 from KEVIN MUTUA 0700000104 on 12/12/26 at 1:55 PM. "
    "New M-PESA balance is Ksh24,400.00. For November and December"
)
RIGHT = {"code": "TLC8N3RW5D", "amount": 1000, "sender": "KEVIN MUTUA"}


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


def test_amounts_in(load):
    amounts_in = load("payments.py").amounts_in
    assert amounts_in("I sent ksh 500 and then KES1,500.00") == [500, 1500]
    assert amounts_in("No money here, only 12 people and code TLC8N3RW5D") == []


def test_amounts_in_leaves_out_the_balance_and_cents(load):
    amounts_in = load("payments.py").amounts_in
    assert amounts_in(TEXT) == [1000], "the balance isn't a payment"
    assert amounts_in("I sent Ksh500.50") == [], "Umoja has whole shillings only: 500.50 isn't 500"


def test_a_right_answer_has_no_problems(load):
    payments = load("payments.py")
    assert payments.problems(payments.Payment(**RIGHT), TEXT) == []
    assert payments.problems(payments.Payment(**{**RIGHT, "sender": "Kevin Mutua"}), TEXT) == []


@pytest.mark.parametrize(
    "wrong",
    [
        {"code": "TLC8N3RW5X"},
        {"code": "TLC8"},
        {"code": None},
        {"amount": 24400},
        {"amount": 100},
        {"amount": None},
        {"sender": "HALIMA YUSUF"},
        {"sender": None},
        {"sender": ""},
    ],
    ids=str,
)
def test_each_wrong_thing_is_found(load, wrong):
    payments = load("payments.py")
    found = payments.problems(payments.Payment(**{**RIGHT, **wrong}), TEXT)
    assert len(found) == 1, f"{wrong} should give exactly one problem, not {found}"


def test_all_problems_are_listed(load):
    payments = load("payments.py")
    invented = payments.Payment(code="ABC1234567", amount=7, sender="Nobody")
    assert len(payments.problems(invented, TEXT)) == 3


def test_read_payment_gives_back_what_is_proven(load, client, ai):
    payments = load("payments.py")
    ai.say(json.dumps(RIGHT), json.dumps({**RIGHT, "code": "TLC5M1SA0K"}))
    assert payments.read_payment(client, "some-model", TEXT) == payments.Payment(**RIGHT)
    with pytest.raises(payments.NotProven, match="TLC5M1SA0K"):  # the reason should say which code it was
        payments.read_payment(client, "some-model", TEXT)


@pytest.mark.parametrize("answer", [json.dumps({**RIGHT, "amount": 24400}), "He paid 1000.", ""])
def test_read_payment_refuses_the_rest(load, client, ai, answer):
    payments = load("payments.py")
    ai.say(answer)
    with pytest.raises(payments.NotProven):
        payments.read_payment(client, "some-model", TEXT)


def test_total_counts_each_code_once(load):
    payments = load("payments.py")
    one = payments.Payment(**RIGHT)
    other = payments.Payment(code="TLC2B9VT7H", amount=500, sender="Baraka")
    assert payments.total([one, other, one]) == 1500
    assert payments.total([]) == 0


def test_kata_numbers_from_nowhere(load):
    strange_numbers = load("kata.py").strange_numbers
    assert strange_numbers("12 members paid KES 6,000 in December.", {12, 6000}) == []
    assert strange_numbers("12 members paid KES 6,500, 3 are late", {12, 6000}) == [6500, 3]
    assert strange_numbers("Everybody paid. Thank you!", set()) == []
