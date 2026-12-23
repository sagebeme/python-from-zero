"""Day 91: Answer from the Rules."""

import openai
import pytest

LOANS = {"number": 5, "text": "Loans. A member may borrow up to three times their own savings.", "score": 0.7}
INTEREST = {"number": 6, "text": "Interest. A loan costs 10 percent.", "score": 0.6}


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def day(load):
    return load("assistant.py")


def test_build_messages(day):
    messages = day.build_messages("How much can I borrow?", [LOANS, INTEREST])
    assert [m["role"] for m in messages] == ["system", "user"]
    assert messages[0]["content"] == day.SYSTEM
    assert messages[1]["content"] == (
        "Rules:\n"
        "[5] Loans. A member may borrow up to three times their own savings.\n"
        "[6] Interest. A loan costs 10 percent.\n\n"
        "Question: How much can I borrow?"
    )


def test_named_sources(day):
    assert day.named_sources("It costs 10 percent [6]. You may borrow [5].", [LOANS, INTEREST]) == [INTEREST, LOANS]
    assert day.named_sources("No numbers here, only 5 and 6.", [LOANS, INTEREST]) == []


def test_named_sources_come_once(day):
    assert day.named_sources("Three times [5]. Really [5].", [LOANS, INTEREST]) == [LOANS]


def test_a_made_up_source_is_left_out(day):
    sources = day.named_sources("Two votes [15]. Three times [5].", [LOANS])
    assert sources == [LOANS], "rule 15 was never sent, so it can't be a source"


def test_ask_sends_the_rules_it_found(day, client, ai):
    index = day.build_index(client, "practice-embed", day.load_rules())
    ai.say("Up to three times your savings [5].")
    answer = day.ask(client, "practice", index, "How much can I borrow?", k=2)
    sent = ai.requests[-1]["messages"][-1]["content"]
    assert "[5] Loans." in sent and "[6] Interest." in sent
    assert "[9]" not in sent, "send only the k best rules"
    assert answer.text == "Up to three times your savings [5]."
    assert [rule["number"] for rule in answer.sources] == [5]


def test_show(day):
    answer = day.Answer("Up to three times your savings [5].", [LOANS])
    assert day.show(answer) == (
        "Up to three times your savings [5].\n  Rule 5: Loans. A member may borrow up to three times their own savings."
    )


def test_show_warns_when_there_is_no_source(day):
    assert day.show(day.Answer("Sunny.", [])) == "Sunny.\n  (No source. Check this with Njeri.)"


def test_kata_link_sources(load):
    link_sources = load("kata.py").link_sources
    assert link_sources("Three times [5].") == 'Three times <a href="#rule-5">[5]</a>.'
    assert link_sources("[5] and [12]") == '<a href="#rule-5">[5]</a> and <a href="#rule-12">[12]</a>'
    assert link_sources("<b>Free</b> [1]") == '&lt;b&gt;Free&lt;/b&gt; <a href="#rule-1">[1]</a>'
