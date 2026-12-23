"""Sort the chama's messages into loan, payment, absence or other, by learning from examples."""

import csv
import random
import re
from collections import Counter

Example = tuple[str, str]  # a message, and its right label
Model = dict[str, Counter[str]]  # for each label, how often each word was seen


def load_examples(path: str) -> list[Example]:
    """Return the (text, label) pairs in a CSV file."""
    with open(path, encoding="utf-8", newline="") as file:
        return [(row["text"], row["label"]) for row in csv.DictReader(file)]


def words(text: str) -> list[str]:
    """Return the words of `text` in small letters, without punctuation. "Can't" stays one word."""
    return re.findall(r"[a-z0-9']+", text.lower())


def split(examples: list[Example], test_size: int, seed: int) -> tuple[list[Example], list[Example]]:
    """Shuffle a copy of `examples` and return two lists: the ones to train on, and `test_size` to test on."""
    shuffled = examples.copy()
    random.Random(seed).shuffle(shuffled)
    return shuffled[test_size:], shuffled[:test_size]


def train(examples: list[Example]) -> Model:
    """Return a dictionary with a Counter for each label: how often each word was seen in its messages."""
    model: Model = {}
    for text, label in examples:
        model.setdefault(label, Counter()).update(words(text))
    return model


def scores(model: Model, text: str) -> dict[str, float]:
    """Return each label's points for `text`.

    Every word has one point to give. It shares it between the labels, by how often it was seen in each.
    A word that was never seen gives nothing.
    """
    points = {label: 0.0 for label in model}
    for word in words(text):
        seen = sum(counts[word] for counts in model.values())
        if seen:
            for label, counts in model.items():
                points[label] += counts[word] / seen
    return points


def classify(model: Model, text: str) -> str:
    """Return the label with the most points, or "other" when no word of `text` was ever seen."""
    points = scores(model, text)
    if not any(points.values()):
        return "other"
    return max(points, key=lambda label: points[label])


def accuracy(model: Model, examples: list[Example]) -> float:
    """Return the share of `examples` that `model` labels correctly, from 0.0 to 1.0. No examples gives 0.0."""
    if not examples:
        return 0.0
    right = sum(classify(model, text) == label for text, label in examples)
    return right / len(examples)


def main() -> None:
    training, test = split(load_examples("messages.csv"), test_size=12, seed=7)
    model = train(training)
    print(f"Trained on {len(training)} messages.")
    print(f"Right on messages it learned from: {accuracy(model, training):.0%}")
    print(f"Right on messages it never saw:    {accuracy(model, test):.0%}")
    for text, label in test:
        guess = classify(model, text)
        if guess != label:
            print(f"  wrong: {text!r} is {label}, it said {guess}")


if __name__ == "__main__":
    main()
