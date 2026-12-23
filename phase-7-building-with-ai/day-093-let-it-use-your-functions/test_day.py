"""Day 93: Let It Use Your Functions."""

import json

import openai
import pytest


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def day(load):
    return load("tools.py")


def test_loan_cost(day):
    assert day.loan_cost(9000) == {"amount": 9000, "interest": 900, "total": 9900}
    cost = day.loan_cost(1500)
    assert cost["interest"] == 150 and isinstance(cost["interest"], int), "whole shillings, so an int"


def test_describe(day):
    tool = day.describe("loan_cost")
    assert tool["type"] == "function"
    assert tool["function"]["name"] == "loan_cost"
    assert tool["function"]["description"] == day.TOOLS["loan_cost"][2]
    amount = tool["function"]["parameters"]["properties"]["amount"]
    assert amount["type"] == "integer"
    assert amount.get("description"), "tell the model what the amount is: Field(description=...)"
    assert tool["function"]["parameters"]["required"] == ["amount"]


def test_run_tool(day):
    assert json.loads(day.run_tool("get_savings", '{"member": "Halima Yusuf"}')) == {
        "member": "Halima Yusuf",
        "savings": 4500,
    }
    assert json.loads(day.run_tool("loan_cost", '{"amount": 9000}'))["total"] == 9900


@pytest.mark.parametrize(
    ("name", "arguments"),
    [
        ("delete_member", '{"member": "Kevin Mutua"}'),
        ("loan_cost", '{"amount": 90'),
        ("loan_cost", '{"money": 9000}'),
        ("loan_cost", '{"amount": -5}'),
        ("loan_cost", ""),
        ("get_savings", '{"member": "Kevin"}'),
    ],
)
def test_the_models_mistakes_become_an_error_it_can_read(day, name, arguments):
    result = json.loads(day.run_tool(name, arguments))
    assert list(result) == ["error"] and result["error"], f"{name} with {arguments} should give an error"


def test_no_tool_needed(day, client, ai):
    ai.say("Habari!")
    assert day.answer(client, "practice", "Hello") == "Habari!"
    assert len(ai.requests) == 1
    assert [t["function"]["name"] for t in ai.requests[0]["tools"]] == ["get_savings", "loan_cost"]


def test_the_round_trip(day, client, ai):
    ai.call("get_savings", member="Halima Yusuf")
    ai.say("Halima has saved KES 4,500.")
    assert day.answer(client, "practice", "What has Halima saved?") == "Halima has saved KES 4,500."
    system, user, asked, result = ai.requests[1]["messages"]
    assert asked["role"] == "assistant", "the model's own request must go back to it too"
    assert asked["tool_calls"][0]["function"]["name"] == "get_savings"
    assert result["role"] == "tool"
    assert result["tool_call_id"] == asked["tool_calls"][0]["id"], "the result must name the call it belongs to"
    assert json.loads(result["content"])["savings"] == 4500


def test_a_mistake_goes_back_to_the_model(day, client, ai):
    ai.call_raw("loan_cost", "{oops")
    ai.say("Sorry, I couldn't work that out.")
    assert day.answer(client, "practice", "What does 9000 cost?") == "Sorry, I couldn't work that out."
    assert "error" in json.loads(ai.requests[1]["messages"][-1]["content"])


def test_kata_tool_log(load):
    tool_log = load("kata.py").tool_log
    call = {"id": "1", "function": {"name": "get_savings", "arguments": '{"member": "Halima Yusuf"}'}}
    other = {"id": "2", "function": {"name": "loan_cost", "arguments": '{"amount": 9000}'}}
    messages = [
        {"role": "user", "content": "Can Halima borrow 9000?"},
        {"role": "assistant", "tool_calls": [call, other]},
        {"role": "tool", "tool_call_id": "1", "content": "{}"},
        {"role": "assistant", "content": "Yes."},
    ]
    assert tool_log(messages) == ['get_savings {"member": "Halima Yusuf"}', 'loan_cost {"amount": 9000}']
    assert tool_log(messages[:1]) == []
