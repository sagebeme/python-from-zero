"""Day 86: Data, Not Chat."""

import datetime as dt
import json

import openai
import pytest
from pydantic import BaseModel, ValidationError

GOOD = {"member": "Halima", "amount": 9000, "months": 2, "purpose": "a sewing machine"}
MESSAGE = "It's Halima. Can I borrow 9,000 for a sewing machine?"


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


def mistakes_in(form, text):
    with pytest.raises(ValidationError) as caught:
        form.model_validate_json(text)
    return caught.value


def test_response_format_is_made_from_the_class(load):
    class Fine(BaseModel):
        shillings: int

    asked = load("loan_request.py").response_format(Fine)
    assert asked["type"] == "json_schema"
    assert asked["json_schema"] == {"name": "Fine", "strict": True, "schema": Fine.model_json_schema()}


def test_complaints_name_each_field(load):
    loan_request = load("loan_request.py")
    error = mistakes_in(loan_request.LoanRequest, json.dumps({**GOOD, "amount": "a lot", "months": 0}))
    lines = loan_request.complaints(error).splitlines()
    assert [line.split(": ")[0] for line in lines] == ["amount", "months"]
    assert all(len(line.split(": ", 1)[1]) > 5 for line in lines), "say what's wrong with it, too"


def test_complaints_about_something_that_isnt_json(load):
    loan_request = load("loan_request.py")
    error = mistakes_in(loan_request.LoanRequest, "Halima wants a loan.")
    assert loan_request.complaints(error).startswith("answer: ")


def test_a_good_answer_needs_one_call(load, client, ai):
    loan_request = load("loan_request.py")
    ai.say(json.dumps(GOOD))
    assert loan_request.extract(client, "some-model", MESSAGE) == loan_request.LoanRequest(**GOOD)
    assert len(ai.requests) == 1
    sent = ai.requests[0]
    assert sent["response_format"] == loan_request.response_format(loan_request.LoanRequest)
    assert sent["messages"][0]["role"] == "system"
    assert MESSAGE in sent["messages"][-1]["content"]


def test_not_said_is_a_good_answer(load, client, ai):
    ai.say(json.dumps({"member": "Musa", "amount": None, "months": None, "purpose": None}))
    request = load("loan_request.py").extract(client, "some-model", "Musa wants a loan")
    assert request is not None and request.amount is None
    assert len(ai.requests) == 1, "null is allowed, so there's nothing to repair"


def test_a_bad_answer_is_sent_back_once(load, client, ai):
    loan_request = load("loan_request.py")
    bad = json.dumps({**GOOD, "amount": "nine thousand"})
    ai.say(bad, json.dumps(GOOD))
    assert loan_request.extract(client, "some-model", MESSAGE).amount == 9000
    assert len(ai.requests) == 2
    again = ai.requests[1]["messages"]
    assert [m["role"] for m in again] == ["system", "user", "assistant", "user"]
    assert again[2]["content"] == bad, "send the model its own bad answer, so it knows what to mend"
    assert "amount" in again[3]["content"], "tell the model which field is wrong"
    assert "response_format" in ai.requests[1], "ask for the same shape the second time"


def test_it_gives_up_after_one_repair(load, client, ai):
    loan_request = load("loan_request.py")
    ai.say("Halima wants a loan!", "I said: she wants a loan!", json.dumps(GOOD))
    with pytest.raises(loan_request.NoGoodAnswer):
        loan_request.extract(client, "some-model", MESSAGE)
    assert len(ai.requests) == 2, "one try and one repair, no more"


def test_kata_wrapped_in_backticks(load):
    kata = load("kata.py")
    text = '{"member": "Kevin", "meeting": "2027-01-09", "reason": null}'
    wanted = kata.Absence(member="Kevin", meeting=dt.date(2027, 1, 9), reason=None)
    assert kata.read_absence(text) == wanted
    assert kata.read_absence(f"```json\n{text}\n```") == wanted
    assert kata.read_absence(f"\n```\n{text}\n```\n") == wanted
    assert kata.read_absence("Kevin can't come.") is None
    assert kata.read_absence(text.replace("01-09", "02-30")) is None, "30 February doesn't exist"
