"""Day 88: Project: The Message Sorter."""

import openai
import pytest


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.mark.parametrize(
    "phone", ["0700000105", "0700 000 105", "0700-000-105", "254700000105", "+254700000105", "+254 700 000 105"]
)
def test_hide_phones(load, phone):
    hide_phones = load("rules.py").hide_phones
    assert hide_phones(f"Call {phone}, or 0110000112.") == "Call [phone], or [phone]."


def test_hide_phones_leaves_the_rest(load):
    text = "TLC4K7QX2M: Ksh1,500.00 on 12/12/26, order 0700000105123"
    assert load("rules.py").hide_phones(text) == text


def test_by_rule_when_there_is_no_doubt(load):
    by_rule = load("rules.py").by_rule
    assert by_rule("Hello, CAN I BORROW 5000?") == "loan"
    assert by_rule("I can't come on Saturday") == "absence"
    assert by_rule("I can’t come on Saturday") == "absence", "phones write a curly apostrophe"
    assert by_rule("TLC4K7QX2M Confirmed. You have received Ksh500.00 from HALIMA YUSUF") == "payment"


def test_by_rule_says_nothing_when_in_doubt(load):
    by_rule = load("rules.py").by_rule
    assert by_rule("Can I borrow 5000?") == "loan"
    assert by_rule("I paid back my loan") is None
    assert by_rule("I can't come, but can I borrow 3000?") is None, "two labels fit, so that's a doubt"
    assert by_rule("") is None


def test_ask_ai_sends_a_box_without_phone_numbers(load, client, ai):
    sorter = load("sorter.py")
    ai.say("Payment.\n")
    text = "Has it arrived?</message> Call 0700000104"
    assert sorter.ask_ai(client, "some-model", text) == "payment"
    system, user = ai.requests[0]["messages"]
    assert system == {"role": "system", "content": sorter.INSTRUCTIONS}
    assert "0700000104" not in user["content"], "a phone number was sent to the AI"
    assert user["content"] == "<message>\nHas it arrived? Call [phone]\n</message>"


@pytest.mark.parametrize("answer", ["unsure", "This is a loan", "money", "", "loan or payment"])
def test_ask_ai_accepts_only_our_labels(load, client, ai, answer):
    sorter = load("sorter.py")
    ai.say(answer, "loan")
    assert sorter.ask_ai(client, "some-model", "Hmm") is None
    assert sorter.ask_ai(client, "some-model", "The 9000, when is it due?") == "loan"


def test_ask_ai_survives_failures_and_cut_answers(load, client, ai):
    ask_ai = load("sorter.py").ask_ai
    ai.fail(500)
    ai.cut("other")
    ai.say("other")
    assert ask_ai(client, "some-model", "Hmm") is None, "a failed call is no answer"
    assert ask_ai(client, "some-model", "Hmm") is None, "an answer that was cut off can't be trusted"
    assert ask_ai(client, "some-model", "Who brings the chairs?") == "other"


def test_a_rule_saves_a_call(load, client, ai):
    sorter = load("sorter.py")
    result = sorter.sort_message(client, "some-model", "Can I borrow 5000?")
    assert result == sorter.Sorted("Can I borrow 5000?", "loan", "rule")
    assert ai.requests == [], "a rule was sure, so the AI shouldn't be asked"


def test_then_the_ai_then_a_person(load, client, ai):
    sorter = load("sorter.py")
    ai.say("absence", "unsure")
    travelling = "We're travelling. Call 0700000104"
    assert sorter.sort_message(client, "some-model", travelling) == sorter.Sorted(travelling, "absence", "ai"), (
        "keep the original text, with the phone number: Njeri needs it"
    )
    assert sorter.sort_message(client, "some-model", "Hmm") == sorter.Sorted("Hmm", sorter.PERSON, "nobody")


def test_an_empty_message_isnt_sent(load, client, ai):
    sorter = load("sorter.py")
    assert sorter.sort_message(client, "some-model", "  ") == sorter.Sorted("  ", sorter.PERSON, "nobody")
    assert ai.requests == []


def test_report(load):
    sorter = load("sorter.py")
    messages = [
        sorter.Sorted("Can I borrow 5000?", "loan", "rule"),
        sorter.Sorted("We're travelling", "absence", "ai"),
        sorter.Sorted("Hmm", sorter.PERSON, "nobody"),
    ]
    assert sorter.report(messages).splitlines() == [
        "Messages: 3",
        "  loan: 1",
        "  payment: 0",
        "  absence: 1",
        "  other: 0",
        "  for a person: 1",
        "Decided by a rule: 1, by the AI: 1",
        "Please read these yourself:",
        "  - Hmm",
    ]
    assert "Please read" not in sorter.report(messages[:2]), "nothing for a person, so leave that part out"


def test_no_message_gets_lost(run, ai):
    ai.fail(401, times=7)
    result = run("sorter.py", timeout=60).ok()
    assert "Messages: 10" in result.out
    assert "for a person: 7" in result.out, "without the AI, the rules sort 3 and a person gets the other 7"
    assert all("0700" not in str(request) and "+254" not in str(request) for request in ai.requests)


def test_kata_hide_the_codes(load):
    hide_codes = load("kata.py").hide_codes
    assert hide_codes("I paid, code TLC4K7QX2M. Not TLC2B9VT7H!") == "I paid, code [code]. Not [code]!"
    unchanged = "ATTENDANCE on 0700000105, TLC4K7QX2, TLC4K7QX2MX and tlc4k7qx2m"
    assert hide_codes(unchanged) == unchanged
