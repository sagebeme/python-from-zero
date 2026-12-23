"""Day 90: Find What I Mean."""

import json

import openai
import pytest

MODEL = "practice-embed"
SMALL = [
    {"number": 3, "text": "A member who comes late pays a fine."},
    {"number": 5, "text": "A member may borrow three times their savings."},
    {"number": 11, "text": "A new member pays a joining fee."},
]


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def day(load):
    return load("search.py")


def test_split_rules(day, work):
    rules = day.split_rules((work / "rules.md").read_text(encoding="utf-8"))
    assert [rule["number"] for rule in rules] == list(range(1, 13)), "expected the numbers 1 to 12, as int"
    assert rules[2] == {"number": 3, "text": "Lateness. A member who comes late pays a fine of 50 shillings."}


def test_build_index(day, client, ai):
    index = day.build_index(client, MODEL, SMALL)
    assert index["model"] == MODEL
    assert [p["number"] for p in index["pieces"]] == [3, 5, 11]
    assert len(index["pieces"][0]["vector"]) == 256
    assert ai.embedded == [rule["text"] for rule in SMALL], "send each rule's text once"
    assert "vector" not in SMALL[0], "the rules that were passed in have changed"


def test_the_index_survives_a_file(day, client, work):
    index = day.build_index(client, MODEL, SMALL)
    day.save_index(index, "small.json")
    assert json.loads((work / "small.json").read_text(encoding="utf-8")) == index
    assert day.load_index("small.json", MODEL) == index


def test_an_index_of_another_model_is_refused(day):
    with open("old.json", "w", encoding="utf-8") as f:
        json.dump({"model": "another-model", "pieces": []}, f)
    with pytest.raises(ValueError):
        day.load_index("old.json", MODEL)


def test_search_finds_the_best_first(day, client):
    index = day.build_index(client, MODEL, SMALL)
    found = day.search(client, index, "Can I get a loan?", k=2)
    assert len(found) == 2
    assert found[0]["number"] == 5
    assert found[0]["score"] >= found[1]["score"]
    assert "vector" not in found[0], "leave the long list of numbers out of the result"


def test_search_uses_the_models_name_from_the_index(day, client, monkeypatch):
    index = {**day.build_index(client, MODEL, SMALL), "model": "the-index-model"}
    asked = []
    real = day.embed
    monkeypatch.setattr(day, "embed", lambda c, model, texts: asked.append(model) or real(c, model, texts))
    day.search(client, index, "loan")
    assert asked == ["the-index-model"]


def test_hit_rate(day, client):
    index = day.build_index(client, MODEL, SMALL)
    questions = [
        {"question": "Can I get a loan?", "rule": 5},
        {"question": "What is the penalty for being late?", "rule": 3},
        {"question": "What does it cost to join?", "rule": 11},
        {"question": "Can I get a mkopo?", "rule": 11},
    ]
    assert day.hit_rate(client, index, questions, k=1) == 0.75
    assert day.hit_rate(client, index, questions, k=3) == 1.0
    with pytest.raises(ValueError):
        day.hit_rate(client, index, [], k=1)


def test_kata_cut(load):
    cut = load("kata.py").cut
    assert cut("one two three four five six seven", 3, 1) == ["one two three", "three four five", "five six seven"]
    assert cut("one two three four", 3, 0) == ["one two three", "four"]
    assert cut("one two", 5, 2) == ["one two"]
    assert cut("", 5, 2) == []
    with pytest.raises(ValueError):
        cut("one two", 2, 2)
