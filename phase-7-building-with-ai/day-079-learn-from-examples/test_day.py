"""Day 79: Learn from Examples."""

from collections import Counter

import pytest

EXAMPLES = [
    ("Can I borrow 5000?", "loan"),
    ("I sent 500", "payment"),
    ("sent 500 today", "payment"),
]


def test_split_loses_nothing_and_shares_nothing(load):
    split = load("classify.py").split
    examples = [(f"message {n}", "other") for n in range(20)]
    training, test = split(examples, 5, seed=1)
    assert len(training) == 15 and len(test) == 5, "5 messages should be put aside for the test, 15 stay"
    assert sorted(training + test) == sorted(examples), "a message got lost, or is in both lists"


def test_split_shuffles_the_same_way_for_the_same_seed(load):
    split = load("classify.py").split
    examples = [(f"message {n}", "other") for n in range(20)]
    before = examples.copy()
    first = split(examples, 5, seed=1)
    assert examples == before, "split has changed the list it was given: shuffle a copy"
    assert first == split(examples, 5, seed=1), "the same seed should give the same two lists"
    assert first != split(examples, 5, seed=2), "another seed should give other lists"
    assert first[0] + first[1] != before and first[1] + first[0] != before, "the messages weren't shuffled"


def test_train_counts_words_for_each_label(load):
    model = load("classify.py").train(EXAMPLES)
    assert set(model) == {"loan", "payment"}
    assert model["payment"] == Counter({"sent": 2, "500": 2, "i": 1, "today": 1})
    assert model["loan"]["borrow"] == 1


def test_scores_share_each_words_point(load):
    classify = load("classify.py")
    model = {"loan": Counter({"i": 1, "borrow": 1}), "payment": Counter({"i": 3, "sent": 2})}
    assert classify.scores(model, "I sent") == pytest.approx({"loan": 0.25, "payment": 1.75})
    assert classify.scores(model, "Habari") == {"loan": 0, "payment": 0}, "a word never seen gives no points"


def test_classify(load):
    classify = load("classify.py")
    model = classify.train(EXAMPLES)
    assert classify.classify(model, "Please may I BORROW?") == "loan"
    assert classify.classify(model, "It was sent.") == "payment"
    assert classify.classify(model, "Habari ya asubuhi") == "other"
    assert classify.classify(model, "") == "other"


def test_accuracy(load):
    classify = load("classify.py")
    model = classify.train(EXAMPLES)
    test = [("borrow", "loan"), ("sent", "payment"), ("today", "payment"), ("sent", "absence")]
    assert classify.accuracy(model, test) == 0.75
    assert classify.accuracy(model, []) == 0.0, "with no examples, return 0.0"


def test_it_really_learns_from_the_file(load):
    classify = load("classify.py")
    training, test = classify.split(classify.load_examples("messages.csv"), 12, seed=7)
    model = classify.train(training)
    assert classify.accuracy(model, training) > 0.9
    assert classify.accuracy(model, test) > 0.4, "choosing blindly would get about 0.25"


def test_kata_what_gets_mixed_up(load):
    mix_ups = load("kata.py").mix_ups
    right = ["loan", "other", "other", "absence", "absence", "payment"]
    guessed = ["loan", "loan", "loan", "payment", "other", "payment"]
    assert mix_ups(right, guessed) == [
        ("other", "loan", 2),
        ("absence", "other", 1),
        ("absence", "payment", 1),
    ]
    assert mix_ups(["loan"], ["loan"]) == [], "a correct guess isn't a mix-up"
