"""Day 96: Is It Any Good?"""

import json

import pytest

LOANS = {"question": "How much can I borrow?", "rule": 5, "must": ["three times", "savings"]}
WIFI = {"question": "What is the wifi password?", "rule": None, "must": []}


@pytest.fixture
def day(load):
    return load("evals.py")


def test_a_right_answer(day):
    assert day.is_right(LOANS, {"text": "Three times your savings [5].", "rule": 5}) is True


def test_wrong_answers(day):
    assert day.is_right(LOANS, {"text": "Three times your savings [6].", "rule": 6}) is False, "the wrong rule"
    assert day.is_right(LOANS, {"text": "Ten times your savings [5].", "rule": 5}) is False, "the wrong fact"
    assert day.is_right(LOANS, {"text": "Three times [5].", "rule": 5}) is False, "EVERY text in must is needed"
    assert day.is_right(LOANS, {"text": "I don't know.", "rule": None}) is False


def test_a_question_the_rules_dont_answer(day):
    assert day.is_right(WIFI, {"text": "I don't know. Ask Njeri.", "rule": None}) is True
    assert day.is_right(WIFI, {"text": "It's umoja2026.", "rule": None}) is False, "no rule, but it still made it up"
    assert day.is_right(WIFI, {"text": "I don't know, but see [2].", "rule": 2}) is False


def test_run_evals(day):
    def ask(question):
        return {"text": "Three times your savings [5].", "rule": 5}

    assert day.run_evals(ask, [LOANS, WIFI]) == {LOANS["question"]: True, WIFI["question"]: False}


def test_a_crash_is_a_wrong_answer(day):
    def ask(question):
        if "borrow" in question:
            raise RuntimeError("the model is down")
        return {"text": "I don't know.", "rule": None}

    assert day.run_evals(ask, [LOANS, WIFI]) == {LOANS["question"]: False, WIFI["question"]: True}


def test_score(day):
    assert day.score({"a": True, "b": False, "c": True, "d": True}) == "3 of 4 (75%)"
    assert day.score({"a": False}) == "0 of 1 (0%)"
    with pytest.raises(ValueError):
        day.score({})


def test_compare(day):
    old = {"a": True, "b": False, "c": True, "d": False}
    new = {"a": True, "b": True, "c": False, "d": False}
    assert day.compare(old, new) == {"fixed": ["b"], "broken": ["c"]}


def test_kata_chance_of_at_least(load):
    chance = load("kata.py").chance_of_at_least
    assert chance(0, 10, 0.7) == pytest.approx(1)
    assert chance(1, 1, 0.7) == pytest.approx(0.7)
    assert chance(9, 10, 0.7) == pytest.approx(0.1493, abs=0.0001)


def test_the_marking_catches_500_shillings(day, work):
    questions = json.loads((work / "questions.json").read_text(encoding="utf-8"))
    late = next(q for q in questions if q["rule"] == 3)
    assert day.is_right(late, {"text": "Coming late costs 50 shillings [3].", "rule": 3}) is True
    assert day.is_right(late, {"text": "Coming late costs 500 shillings [3].", "rule": 3}) is False, (
        "'50' stands in '500' too. Change what questions.json looks for"
    )
