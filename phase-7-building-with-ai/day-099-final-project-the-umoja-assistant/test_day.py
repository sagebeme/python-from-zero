"""Day 99: Final Project: The Umoja Assistant."""

import re

import openai
import pytest

PENALTY = "What is the penalty for coming late?"


@pytest.fixture
def day(load):
    return load("assistant.py")


@pytest.fixture
def halima(day):
    return day.Member("0700000105", "Halima Yusuf", 4500)


@pytest.fixture
def musa(day):
    return day.Member("0700000112", "Musa Hassan", 8000, loan_left=3300)


@pytest.fixture
def assistant(day, ai):
    import search

    client = openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)
    return day.Assistant(client, "practice", search.build_index(client, "practice-embed", search.load_rules()))


# lookup.py


def test_loan_limit(load, halima, musa):
    loan_limit = load("lookup.py").loan_limit
    assert loan_limit(halima) == 13500
    assert loan_limit(musa) == 0, "only one loan at a time"


def test_run_tool(load, halima, musa):
    run_tool = load("lookup.py").run_tool
    assert run_tool(halima, "my_savings") == "Halima Yusuf has saved KES 4,500."
    assert run_tool(halima, "my_loan_limit") == "Halima Yusuf can borrow up to KES 13,500."
    assert run_tool(musa, "my_loan_limit") == (
        "Musa Hassan still has KES 3,300 of a loan to pay, and can't borrow before that."
    )
    assert run_tool(halima, "delete_member") == "There's no tool called delete_member."


# page.py


def test_to_html(load):
    to_html = load("page.py").to_html
    assert str(to_html("Pay 50 [3].")) == 'Pay 50 <a href="#rule-3">[3]</a>.'
    assert "<script>" not in to_html("<script>alert(1)</script> [3]"), "escape the text before you add the links"
    assert hasattr(to_html("Hello"), "__html__"), "return Markup, or the template will escape your links too"


# assistant.py: check

RULES = [
    {"number": 3, "text": "Lateness. A member who comes late pays a fine of 50 shillings.", "score": 0.7},
    {"number": 4, "text": "Absence. A member who misses a meeting pays a fine of 100 shillings.", "score": 0.4},
]


def test_check_lets_a_good_answer_through(day):
    reply = day.check("Missing costs 100 [4]. Late costs 50 [3], yes [3].", "What does it cost?", RULES, [])
    assert reply.text.startswith("Missing costs 100") and reply.why == ""
    assert [rule["number"] for rule in reply.sources] == [3, 4]


def test_check_lets_a_tools_result_through(day):
    reply = day.check("You've saved KES 4,500.", "My savings?", RULES, ["Halima Yusuf has saved KES 4,500."])
    assert (reply.text, reply.sources) == ("You've saved KES 4,500.", [])


def test_check_allows_an_amount_from_the_question(day):
    results = ["Halima Yusuf can borrow up to KES 13,500."]
    assert day.check("Yes, 9,000 is under 13,500.", "Can I borrow 9000?", [], results).why == ""


@pytest.mark.parametrize(
    ("text", "results", "why"),
    [
        ("Two votes [15].", [], "made-up source"),
        ("Late costs 50 [3], and see [15].", [], "made-up source"),
        ("The password is umoja.", [], "no source"),
        ("Missing costs 1,000 [4].", [], "made-up amount"),
        ("You've saved KES 45,000.", ["Halima Yusuf has saved KES 4,500."], "made-up amount"),
    ],
)
def test_check_refuses(day, text, results, why):
    reply = day.check(text, "Tell me.", RULES, results)
    assert (reply.text, reply.sources, reply.why) == (day.DONT_KNOW, [], why)


# assistant.py: ask


def test_a_question_about_the_rules(day, assistant, halima, ai):
    ai.say("Coming late costs 50 shillings [3].")
    budget = day.Budget()
    reply = assistant.ask(halima, PENALTY, budget)
    assert reply.text == "Coming late costs 50 shillings [3]."
    assert [rule["number"] for rule in reply.sources] == [3]
    sent = ai.requests[0]
    assert "[3] Lateness." in sent["messages"][-1]["content"] and PENALTY in sent["messages"][-1]["content"]
    assert "[9]" not in sent["messages"][-1]["content"], "send only rules that score at least the minimum"
    assert [t["function"]["name"] for t in sent["tools"]] == ["my_savings", "my_loan_limit"]
    assert budget.used > 0, "count the tokens of each request"


def test_a_question_about_the_members_own_money(assistant, halima, ai):
    ai.call("my_savings", member="Kevin Mutua")
    ai.say("Halima, you've saved KES 4,500.")
    assert assistant.ask(halima, "What has Kevin saved?", day_budget()).text == "Halima, you've saved KES 4,500."
    result = ai.requests[1]["messages"][-1]
    assert result["role"] == "tool"
    assert result["content"] == "Halima Yusuf has saved KES 4,500.", "a tool always answers about the logged-in member"


def day_budget():
    from limits import Budget

    return Budget()


def test_a_tool_that_doesnt_exist_proves_nothing(day, assistant, halima, ai):
    ai.call("find_password")
    ai.say("The password is umoja2026.")
    reply = assistant.ask(halima, "What is the wifi password?", day.Budget())
    assert ai.requests[1]["messages"][-1]["content"] == "There's no tool called find_password."
    assert (reply.text, reply.why) == (day.DONT_KNOW, "no source")


def test_it_stops_after_its_steps(day, assistant, halima, ai):
    for _ in range(9):
        ai.call("my_savings")
    reply = assistant.ask(halima, "My savings?", day.Budget())
    assert (reply.text, reply.why) == (day.DONT_KNOW, "too many steps")
    assert len(ai.requests) == 4


def test_it_stops_when_the_budget_is_used_up(day, assistant, halima, ai):
    for _ in range(9):
        ai.call("my_savings")
    reply = assistant.ask(halima, "My savings?", day.Budget(most=10))
    assert (reply.text, reply.why) == (day.USED_UP, "budget")
    assert len(ai.requests) == 1


def test_when_the_ai_is_down(day, assistant, halima, ai):
    ai.call("my_savings")
    ai.fail(500)
    reply = assistant.ask(halima, "My savings?", day.Budget())
    assert (reply.text, reply.why) == (day.NOT_NOW, "AI is down")


# The whole website


@pytest.fixture
def browser(load, ai):
    from fastapi.testclient import TestClient

    client = TestClient(load("app.py").app)
    token = re.search(r'name="token" value="(\w+)"', client.get("/").text)[1]
    page = client.post("/login", data={"phone": "0700000105", "code": "acacia", "token": token})
    token = re.search(r'name="token" value="(\w+)"', page.text)[1]
    return lambda question: client.post("/ask", data={"question": question, "token": token})


def test_the_website_shows_a_safe_answer_with_its_source(browser, ai):
    ai.say("<img src=x> Coming late costs 50 shillings [3].")
    page = browser(PENALTY).text
    assert '<a href="#rule-3">[3]</a>' in page
    assert 'id="rule-3">Rule 3: Lateness.' in page
    assert "<img" not in page and "&lt;img" in page


def test_the_website_knows_who_is_asking(browser, ai):
    ai.call("my_loan_limit")
    ai.say("You can borrow up to KES 13,500.")
    assert "KES 13,500" in browser("How much can I borrow?").text
    assert ai.requests[1]["messages"][-1]["content"] == "Halima Yusuf can borrow up to KES 13,500."


def test_kata_log_line(load):
    log_line = load("kata.py").log_line
    assert log_line("no source", 310, "Am I in debt, Atieno?!") == "why=no source tokens=310 question=22 letters"
    assert log_line("", 95, "Hi") == "why=fine tokens=95 question=2 letters"
