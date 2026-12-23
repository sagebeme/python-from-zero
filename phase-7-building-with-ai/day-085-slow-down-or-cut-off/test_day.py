"""Day 85: Slow, Down or Cut Off."""

from types import SimpleNamespace as Thing

import openai
import pytest

ONE = [{"role": "user", "content": "What are the rules?"}]


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def error_from(client, ai):
    """Give the real exception that the openai package raises for a status code."""

    def error_from(status, retry_after=None):
        ai.fail(status, retry_after=retry_after)
        with pytest.raises(openai.APIStatusError) as caught:
            client.chat.completions.create(model="some-model", messages=ONE)
        return caught.value

    return error_from


def test_worth_retrying(load, error_from):
    worth_retrying = load("careful.py").worth_retrying
    request = error_from(500).request
    assert worth_retrying(openai.APITimeoutError(request=request)) is True
    assert worth_retrying(openai.APIConnectionError(request=request)) is True
    for status in (429, 500, 503):
        assert worth_retrying(error_from(status)) is True, f"{status} can be gone a little later"
    for status in (400, 401, 404):
        assert worth_retrying(error_from(status)) is False, f"{status} will be just as wrong next time"


def test_wait_time(load, error_from):
    wait_time = load("careful.py").wait_time
    assert wait_time(error_from(429, retry_after=7), 1) == 7, "do what Retry-After says"
    assert wait_time(error_from(429, retry_after=0), 3) == 0
    assert [wait_time(error_from(500), n) for n in (1, 2, 3, 4)] == [1, 2, 4, 8]
    timeout = openai.APITimeoutError(request=error_from(500).request)
    assert wait_time(timeout, 2) == 2, "a timeout has no response and no headers"


def test_ask_tries_again_and_waits(load, client, ai):
    waited = []
    ai.fail(429, retry_after=5)
    ai.fail(500)
    ai.say("We meet at 2.")
    assert load("careful.py").ask(client, "some-model", ONE, sleep=waited.append) == "We meet at 2."
    assert waited == [5, 2], "first what Retry-After asked for, then 2 seconds after the second try"
    assert len(ai.requests) == 3


def test_ask_gives_up_after_the_last_try(load, client, ai):
    waited = []
    ai.fail(500, times=5)
    with pytest.raises(openai.InternalServerError):
        load("careful.py").ask(client, "some-model", ONE, tries=3, sleep=waited.append)
    assert len(ai.requests) == 3
    assert waited == [1, 2], "don't wait after the last try"


def test_ask_doesnt_repeat_a_hopeless_request(load, client, ai):
    waited = []
    ai.fail(401, times=3)
    with pytest.raises(openai.AuthenticationError):
        load("careful.py").ask(client, "some-model", ONE, sleep=waited.append)
    assert len(ai.requests) == 1 and waited == []


def test_ask_tries_again_after_a_timeout(load, ai):
    impatient = openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0, timeout=1.5)
    waited = []
    ai.slow(3, "Too late.")
    ai.say("In time.")
    assert load("careful.py").ask(impatient, "some-model", ONE, sleep=waited.append) == "In time."
    assert waited == [1]


def test_a_cut_answer_is_not_an_answer(load, client, ai):
    careful = load("careful.py")
    ai.cut("Every member pays")
    with pytest.raises(careful.CutOff) as caught:
        careful.ask(client, "some-model", ONE, max_answer=20)
    assert caught.value.text == "Every member pays", "keep the part that did arrive"
    assert len(ai.requests) == 1, "the same limit would cut it again, so don't repeat it"
    assert ai.requests[0]["max_completion_tokens"] == 20


def test_stream_gives_the_pieces(load, client, ai):
    ai.say("We meet at 2.")
    pieces = list(load("careful.py").stream(client, "some-model", ONE))
    assert "".join(pieces) == "We meet at 2."
    assert len(pieces) > 1, "give each piece when it arrives, not all of it at the end"
    assert ai.requests[0]["stream"] is True


def test_stream_says_when_it_was_cut(load, client, ai):
    careful = load("careful.py")
    ai.cut("Every member pays")
    pieces = []
    with pytest.raises(careful.CutOff) as caught:
        for piece in careful.stream(client, "some-model", ONE):
            pieces.append(piece)
    assert "".join(pieces) == "Every member pays"
    assert caught.value.text == "Every member pays"


def test_stream_skips_chunks_without_text(load):
    def chunk(text, finish=None):
        return Thing(choices=[Thing(delta=Thing(content=text), finish_reason=finish)])

    chunks = [chunk(None), chunk("Hi"), chunk(None, "stop"), Thing(choices=[])]
    client = Thing(chat=Thing(completions=Thing(create=lambda **_: iter(chunks))))
    assert list(load("careful.py").stream(client, "some-model", ONE)) == ["Hi"]


def test_kata_how_long_will_i_wait(load):
    waits = load("kata.py").waits
    assert waits(6, 10) == [1, 2, 4, 8, 10]
    assert waits(3, 60) == [1, 2]
    assert waits(1, 60) == [], "with one try there's nothing to wait for"
