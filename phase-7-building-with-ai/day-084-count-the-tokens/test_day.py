"""Day 84: Count the Tokens."""

from decimal import Decimal

import openai
import pytest

IN, OUT = Decimal("0.50"), Decimal("2.00")
ONE = [{"role": "user", "content": "x" * 400}]  # estimated: 100 + 4 tokens


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


def test_estimate_rounds_up(load):
    estimate = load("cost.py").estimate_tokens

    def message(text):
        return {"role": "user", "content": text}

    assert estimate([message("x" * 8)]) == 6, "8 characters are 2 tokens, and 4 for the message"
    assert estimate([message("x" * 9)]) == 7, "9 characters start a third token: round up"
    assert estimate([message(""), message("hello")]) == 4 + 6
    assert estimate([]) == 0


def test_fits_leaves_room_for_the_answer(load):
    fits = load("cost.py").fits
    assert fits(ONE, max_answer=96, context=200) is True, "104 + 96 is exactly 200, so it fits"
    assert fits(ONE, max_answer=97, context=200) is False


def test_cost_is_exact(load):
    cost = load("cost.py").cost
    assert cost(1200, 300, IN, OUT) == Decimal("0.0012")
    assert cost(1_000_000, 0, Decimal("0.1"), OUT) == Decimal("0.1")
    assert cost(1, 0, IN, OUT) == Decimal("0.0000005"), "don't round: many small amounts add up"


def test_budget_adds_the_real_cost(load, client, ai):
    budget = load("cost.py").Budget(Decimal("1"), IN, OUT)
    ai.say("x" * 39, "x" * 39)  # the practice AI counts these as 10 tokens out, and ONE as 104 in
    assert budget.ask(client, "some-model", ONE, max_answer=500) == "x" * 39
    one_call = Decimal("0.000072")  # 104 x 0.50 + 10 x 2.00 = 72 millionths
    assert budget.spent == one_call, "count what `usage` says, not the most it could have been"
    budget.ask(client, "some-model", ONE, max_answer=500)
    assert budget.spent == 2 * one_call
    assert ai.requests[0]["max_completion_tokens"] == 500, "send the limit, or the answer can be any length"


def test_budget_stops_before_sending(load, client, ai):
    cost = load("cost.py")
    ai.say("This should never be asked for.")
    budget = cost.Budget(Decimal("0.0002"), IN, OUT)
    with pytest.raises(cost.OverBudget):
        budget.ask(client, "some-model", ONE, max_answer=100)  # at most 0.000252
    assert ai.requests == [], "the request was sent before the budget was checked"
    assert budget.spent == 0


def test_budget_counts_what_was_spent_before(load, client, ai):
    cost = load("cost.py")
    ai.say("x" * 39, "x" * 39)
    budget = cost.Budget(Decimal("0.000252"), IN, OUT)
    budget.ask(client, "some-model", ONE, max_answer=100)  # exactly the limit is still allowed
    with pytest.raises(cost.OverBudget):
        budget.ask(client, "some-model", ONE, max_answer=100)
    assert len(ai.requests) == 1


def test_budget_without_usage_counts_the_worst(load):
    from types import SimpleNamespace as Thing

    def create(**_):
        return Thing(usage=None, choices=[Thing(message=Thing(content="Hi"), finish_reason="stop")])

    client = Thing(chat=Thing(completions=Thing(create=create)))
    budget = load("cost.py").Budget(Decimal("1"), IN, OUT)
    assert budget.ask(client, "some-model", ONE, max_answer=100) == "Hi"
    assert budget.spent == Decimal("0.000252")


def test_kata_what_does_a_chat_cost(load):
    tokens_sent = load("kata.py").tokens_sent
    assert tokens_sent(1, 20, 80) == 20
    assert tokens_sent(3, 20, 80) == 360
    assert tokens_sent(10, 20, 80) == 4700
    assert tokens_sent(0, 20, 80) == 0
