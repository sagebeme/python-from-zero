"""Day 94: A Loop with a Limit."""

import json

import openai
import pytest


def yes(name, arguments):
    return True


def no(name, arguments):
    return False


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def day(load):
    return load("agent.py")


@pytest.fixture
def book(day):
    return day.Book()


def test_looking_something_up_needs_no_yes(day, book):
    asked = []
    result = day.do_call(day.make_tools(book), "get_savings", '{"member": "Halima Yusuf"}', lambda *a: asked.append(a))
    assert result == {"member": "Halima Yusuf", "savings": 4500, "loan_limit": 13500}
    assert asked == [], "only ask a person when something changes"


def test_a_change_waits_for_a_yes(day, book):
    seen = []

    def confirm(name, arguments):
        seen.append((name, arguments, list(book.payments)))
        return True

    result = day.do_call(day.make_tools(book), "record_payment", '{"member": "Halima Yusuf", "amount": 500}', confirm)
    assert result["new_total"] == 5000
    assert seen == [("record_payment", {"member": "Halima Yusuf", "amount": 500}, [])], (
        "ask once, with the checked arguments, BEFORE the payment is written"
    )


def test_a_no_changes_nothing(day, book):
    result = day.do_call(day.make_tools(book), "record_payment", '{"member": "Halima Yusuf", "amount": 500}', no)
    assert result == {"error": "The treasurer said no. Don't try again."}
    assert book.payments == [] and book.savings["Halima Yusuf"] == 4500


@pytest.mark.parametrize(
    ("name", "arguments"),
    [
        ("delete_book", "{}"),
        ("record_payment", '{"member": "Halima Yusuf"'),
        ("record_payment", '{"member": "Halima Yusuf", "amount": -500}'),
    ],
)
def test_nonsense_is_refused_before_anyone_is_asked(day, book, name, arguments):
    asked = []
    result = day.do_call(day.make_tools(book), name, arguments, lambda *a: asked.append(a) or True)
    assert list(result) == ["error"]
    assert asked == [], "don't bother a person with a request that can't be done"
    assert book.payments == []


def test_an_error_from_the_function_goes_to_the_model(day, book):
    result = day.do_call(day.make_tools(book), "get_savings", '{"member": "Nobody"}', yes)
    assert result == {"error": "There's no member called Nobody."}


def test_an_answer_without_tools(day, client, ai, book):
    ai.say("Habari!")
    assert day.run_agent(client, "practice", day.make_tools(book), "Hello", no) == "Habari!"
    assert [t["function"]["name"] for t in ai.requests[0]["tools"]] == ["get_savings", "loan_cost", "record_payment"]


def test_two_steps_then_an_answer(day, client, ai, book):
    ai.call("get_savings", member="Halima Yusuf")
    ai.call("loan_cost", amount=9000)
    ai.say("Yes, she can.")
    assert day.run_agent(client, "practice", day.make_tools(book), "Can Halima borrow 9000?", no) == "Yes, she can."
    sent = ai.requests[-1]["messages"]
    assert [m["role"] for m in sent] == ["system", "user", "assistant", "tool", "assistant", "tool"]
    assert json.loads(sent[3]["content"])["savings"] == 4500
    assert json.loads(sent[5]["content"])["total"] == 9900
    assert sent[5]["tool_call_id"] == sent[4]["tool_calls"][0]["id"]


def test_it_stops_at_the_limit(day, client, ai, book):
    for _ in range(10):
        ai.call("get_savings", member="Kevin Mutua")
    with pytest.raises(day.TooManySteps):
        day.run_agent(client, "practice", day.make_tools(book), "Kevin?", no, max_steps=3)
    assert len(ai.requests) == 3, "three steps are three requests to the model"


def test_an_answer_in_the_last_step_still_counts(day, client, ai, book):
    ai.call("get_savings", member="Kevin Mutua")
    ai.say("KES 1,000.")
    assert day.run_agent(client, "practice", day.make_tools(book), "Kevin?", no, max_steps=2) == "KES 1,000."


def test_kata_in_circles(load):
    in_circles = load("kata.py").in_circles
    assert in_circles(["a", "b", "b", "b"]) is True
    assert in_circles(["b", "b", "b", "a"]) is False
    assert in_circles(["b", "b"]) is False
    assert in_circles(["a", "a"], times=2) is True
