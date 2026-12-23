"""Day 80: Guess the Next Word."""

import random
from collections import Counter

import pytest

TEXT = "Kevin is late. Kevin is here. Kevin pays."


def test_train_counts_what_comes_next(load):
    model = load("next_word.py").train(TEXT)
    assert model["kevin"] == Counter({"is": 2, "pays": 1})
    assert model["is"] == Counter({"late": 1, "here": 1})
    assert model["."] == Counter({"kevin": 2}), "a full stop is a token too: it was followed by 'kevin' twice"


def test_chances_make_one(load):
    next_word = load("next_word.py")
    model = next_word.train(TEXT)
    assert next_word.chances(model, "kevin") == pytest.approx({"is": 2 / 3, "pays": 1 / 3})
    assert next_word.chances(model, "habari") == {}, "a word the model never saw should give {}"


def test_temperature_zero_takes_the_likeliest(load):
    pick = load("next_word.py").pick
    options = {"pays": 0.3, "is": 0.6, "asks": 0.1}
    assert {pick(options, 0, random.Random(seed)) for seed in range(30)} == {"is"}


def test_pick_is_repeatable(load):
    pick = load("next_word.py").pick
    options = {"a": 0.25, "b": 0.25, "c": 0.25, "d": 0.25}
    first = [pick(options, 1, random.Random(seed)) for seed in range(20)]
    assert first == [pick(options, 1, random.Random(seed)) for seed in range(20)], "use the rng you were given"
    assert set(first) == set(options), "with equal chances, every word should come up sometimes"


def test_temperature_changes_how_often_rare_words_come(load):
    pick = load("next_word.py").pick
    options = {"is": 0.6, "pays": 0.3}

    def rare(temperature):
        rng = random.Random(1)
        return sum(pick(options, temperature, rng) == "pays" for _ in range(4000)) / 4000

    # weights 1 and 0.25, 1 and 0.5, 1 and 0.71
    assert rare(0.5) == pytest.approx(0.20, abs=0.04)
    assert rare(1) == pytest.approx(0.33, abs=0.04)
    assert rare(2) == pytest.approx(0.41, abs=0.04)
    assert rare(0.001) == 0, "a temperature close to 0 should almost never give a rare word"


def test_write_stops_at_the_full_stop(load):
    next_word = load("next_word.py")
    model = next_word.train("Halima asks for money. Njeri writes.")
    assert next_word.write(model, "halima", 0, random.Random(1)) == "halima asks for money."


def test_write_stops_at_the_limit_or_an_unknown_word(load):
    next_word = load("next_word.py")
    circle = {"the": Counter({"book": 1}), "book": Counter({"the": 1})}
    assert next_word.write(circle, "the", 1, random.Random(1), limit=5) == "the book the book the."
    assert next_word.write(circle, "habari", 1, random.Random(1)) == "habari."


def test_kata_could_it_say_this(load):
    can_say = load("kata.py").can_say
    model = {"a": {"loan": 2, "fine": 1}, "loan": {"is": 1}, "is": {"fifty": 1}, "fifty": {".": 1}}
    assert can_say(model, ["a", "loan", "is", "fifty"]) is True
    assert can_say(model, ["a", "fine", "is"]) is False, "'fine is' was never seen"
    assert can_say(model, ["is", "loan"]) is False, "the order matters"
    assert can_say(model, ["loan"]) is True
    assert can_say(model, ["habari"]) is False
    assert can_say(model, []) is False
