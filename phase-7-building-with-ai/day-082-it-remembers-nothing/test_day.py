"""Day 82: It Remembers Nothing."""

import openai
import pytest

SYSTEM = {"role": "system", "content": "Be kind."}


def said(*roles):
    return [{"role": role, "content": f"{role} {n}"} for n, role in enumerate(roles)]


@pytest.fixture
def conversation(load, ai):
    client = openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)
    return load("chat.py").Conversation(client, "practice", keep=4)


def test_trim_keeps_the_system_message_and_the_last_ones(load):
    trim = load("chat.py").trim
    others = said("user", "assistant", "user", "assistant", "user")
    messages = [SYSTEM, *others]
    assert trim(messages, 3) == [SYSTEM, *others[-3:]]
    assert trim(messages, 99) == messages
    assert len(messages) == 6, "the old list has changed"


def test_trim_starts_with_the_user(load):
    trim = load("chat.py").trim
    others = said("user", "assistant", "user", "assistant", "user")
    assert trim([SYSTEM, *others], 4) == [SYSTEM, *others[-3:]]
    assert trim([SYSTEM, *others], 0) == [SYSTEM]


def test_ask_sends_the_whole_conversation(conversation, ai):
    ai.say("Up to three times your savings.", "Three months.")
    assert conversation.ask("Can I borrow?") == "Up to three times your savings."
    assert conversation.ask("How long do I have?") == "Three months."
    sent = ai.requests[-1]["messages"]
    assert [m["role"] for m in sent] == ["system", "user", "assistant", "user"]
    assert sent[2]["content"] == "Up to three times your savings."


def test_ask_trims_what_it_sends(conversation, ai):
    ai.say(*"abcde")
    for n in range(5):
        conversation.ask(f"question {n}")
    sent = ai.requests[-1]["messages"]
    assert [m["content"] for m in sent[1:]] == ["question 3", "d", "question 4"]


def test_a_failed_question_is_forgotten(conversation, ai):
    ai.fail(500)
    with pytest.raises(openai.OpenAIError):
        conversation.ask("Are you there?")
    ai.say("Yes.")
    conversation.ask("And now?")
    assert [m["content"] for m in ai.requests[-1]["messages"][1:]] == ["And now?"]


def test_kata_transcript(load):
    transcript = load("kata.py").transcript
    messages = [SYSTEM, {"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Habari!"}]
    assert transcript(messages) == "Member: Hi\nUmoja: Habari!"
