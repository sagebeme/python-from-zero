"""Day 81: A Model on Your Laptop."""

import openai
import pytest


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


def test_connect_reads_the_settings(load, monkeypatch):
    monkeypatch.setenv("AI_BASE_URL", "http://localhost:9999/v1")
    monkeypatch.setenv("AI_API_KEY", "a-test-key")
    monkeypatch.setenv("AI_MODEL", "some-model")
    result = load("ask.py").connect()
    assert result is not None, "connect should return two things: the client and the model's name"
    client, model = result
    assert str(client.base_url).startswith("http://localhost:9999/v1")
    assert client.api_key == "a-test-key"
    assert model == "some-model"


def test_ask_sends_one_question(load, client, ai):
    ai.say("Habari!")
    text = load("ask.py").ask(client, "some-model", "Hello")
    assert text == "Habari!", "return the text, not the whole answer object"
    assert len(ai.requests) == 1
    assert ai.requests[0]["model"] == "some-model"
    assert ai.requests[0]["messages"] == [{"role": "user", "content": "Hello"}]


def test_stays_here(load):
    stays_here = load("ask.py").stays_here
    assert stays_here("http://localhost:11434/v1") is True
    assert stays_here("http://127.0.0.1:8000/v1") is True
    assert stays_here("https://api.openai.com/v1") is False
    assert stays_here("https://localhost.example.com/v1") is False, "look at the whole host name, not at a part of it"


def test_the_program_answers_and_goes_on_after_an_error(run, ai):
    ai.fail(400)
    ai.say("A chama is a savings group.")
    result = run("ask.py", stdin="Are you there?\nWhat is a chama?\n\n", timeout=60).ok()
    assert "That didn't work" in result.out
    assert "A chama is a savings group." in result.out


def test_kata_whats_on_the_shelf(load, client):
    assert load("kata.py").model_names(client) == ["practice", "practice-embed"]
