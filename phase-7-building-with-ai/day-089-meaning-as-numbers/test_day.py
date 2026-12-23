"""Day 89: Meaning as Numbers."""

import openai
import pytest


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


def test_dot(load):
    dot = load("similar.py").dot
    assert dot([3, 4], [4, 3]) == 24
    assert dot([1, 0, 2], [5, 9, 1]) == 7


def test_dot_refuses_lists_of_different_lengths(load):
    with pytest.raises(ValueError):
        load("similar.py").dot([1, 2, 3], [1, 2])


def test_length(load):
    length = load("similar.py").length
    assert length([3, 4]) == pytest.approx(5)
    assert length([1, 2, 2]) == pytest.approx(3)


def test_similarity(load):
    similarity = load("similar.py").similarity
    assert similarity([3, 4], [4, 3]) == pytest.approx(0.96)
    assert similarity([1, 0], [0, 7]) == pytest.approx(0)
    assert similarity([1, 0], [-2, 0]) == pytest.approx(-1)


def test_similarity_ignores_how_long_the_arrows_are(load):
    similarity = load("similar.py").similarity
    assert similarity([3, 4], [30, 40]) == pytest.approx(1), "have you divided by both lengths?"


def test_similarity_of_an_empty_arrow_is_zero(load):
    assert load("similar.py").similarity([0, 0], [1, 2]) == 0


def test_embed_asks_once_for_all_texts(load, ai, client):
    texts = ["late", "loan", "meeting"]
    numbers = load("similar.py").embed(client, "practice-embed", texts)
    assert ai.embedded == texts, "each text should be sent once, in order"
    assert len(numbers) == 3
    assert all(isinstance(n, float) for n in numbers[0]), "give back the numbers, not the whole answer object"


def test_closest(load):
    closest = load("similar.py").closest
    assert closest([1, 0], [[0, 1], [5, 1], [1, 1]]) == 1
    assert closest([1, 0], [[-1, 0]]) == 0
    with pytest.raises(ValueError):
        closest([1, 0], [])


def test_the_program_finds_the_late_rule(run, ai):
    assert run("similar.py").ok().lines[-1] == "Closest: A member who comes late pays a fine of 50 shillings."


def test_kata_odd_one_out(load):
    odd_one_out = load("kata.py").odd_one_out
    assert odd_one_out([[1, 0], [0, 1], [2, 0.1]]) == 1
    assert odd_one_out([[1, 0], [1, 0.1], [1, 0.2], [0, 3]]) == 3
