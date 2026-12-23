"""Day 92: I Don't Know."""

import json

import openai
import pytest

RULE = "Loans. A member may borrow up to three times their own savings. Only one loan at a time."


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def day(load):
    return load("careful.py")


@pytest.fixture
def ask(day, client):
    index = day.build_index(client, "practice-embed", day.load_rules())
    return lambda question, **more: day.ask(client, "practice", index, question, **more)


def reply(answer="Three times.", rule=5, quote="up to three times their own savings"):
    return json.dumps({"answer": answer, "rule": rule, "quote": quote})


def test_count_mistakes(day):
    good, bad = [0.7, 0.5, 0.2], [0.1, 0.4]
    assert day.count_mistakes(0.3, good, bad) == (1, 1)
    assert day.count_mistakes(0.0, good, bad) == (0, 2)
    assert day.count_mistakes(0.9, good, bad) == (3, 0)
    assert day.count_mistakes(0.5, good, bad) == (1, 0), "a score equal to the minimum is let through"


def test_a_real_quote_is_found(day):
    assert day.quote_is_there("up to three times their own savings", RULE) is True
    assert day.quote_is_there("  Up to THREE times\n their own savings ", RULE) is True


def test_a_changed_quote_is_not_found(day):
    assert day.quote_is_there("up to ten times their own savings", RULE) is False


def test_a_tiny_quote_proves_nothing(day):
    assert day.quote_is_there("", RULE) is False
    assert day.quote_is_there("a member", RULE) is False


def test_a_good_answer_comes_through(ask, ai):
    ai.say(reply())
    answer = ask("How much can I borrow?")
    assert (answer.text, answer.rule) == ("Three times.", 5)
    assert answer.quote == "up to three times their own savings"


def test_nothing_close_never_reaches_the_model(day, ask, ai):
    answer = ask("What is the wifi password?")
    assert (answer.text, answer.rule, answer.why) == (day.DONT_KNOW, None, "nothing close")
    assert ai.requests == [], "the chat model was asked, although no rule was close enough"


def test_rules_below_the_minimum_are_not_sent(ask, ai):
    ai.say(reply())
    ask("How much can I borrow?", minimum=0.67)
    sent = ai.requests[-1]["messages"][-1]["content"]
    assert "[5]" in sent and "[6]" not in sent, "rule 6 scores 0.65, which is under 0.67"


@pytest.mark.parametrize(
    ("said", "why"),
    [
        ("Three times your savings!", "broken reply"),
        (reply(rule=None, quote=None), "model doesn't know"),
        (reply(rule=15), "wrong rule"),
        (reply(quote="up to ten times their own savings"), "quote not found"),
        (reply(quote=None), "quote not found"),
    ],
)
def test_bad_replies_become_i_dont_know(day, ask, ai, said, why):
    ai.say(said)
    answer = ask("How much can I borrow?")
    assert (answer.text, answer.rule, answer.why) == (day.DONT_KNOW, None, why)


def test_kata_kind_no(load):
    kind_no = load("kata.py").kind_no
    found = [{"number": 5, "text": RULE, "score": 0.4}, {"number": 6, "text": "Interest. 10 percent.", "score": 0.3}]
    assert kind_no(found) == "I'm not sure. These rules may help: Loans (5), Interest (6). Or ask Njeri."
    assert kind_no(found[:1]) == "I'm not sure. These rules may help: Loans (5). Or ask Njeri."
    assert kind_no([]) == "I don't know. Please ask Njeri."
