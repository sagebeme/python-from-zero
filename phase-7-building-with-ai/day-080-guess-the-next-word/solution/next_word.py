"""A tiny language model: it guesses the next word from the one before it."""

import random
import re
import sys
from collections import Counter

Model = dict[str, Counter[str]]  # for each word, how often each other word came right after it


def tokens(text: str) -> list[str]:
    """Return the words of `text` in small letters. Each full stop is a token of its own."""
    return re.findall(r"[a-z]+|\.", text.lower())


def train(text: str) -> Model:
    """Return, for each token of `text`, a Counter of the tokens that came right after it."""
    model: Model = {}
    words = tokens(text)
    for word, following in zip(words, words[1:], strict=False):
        model.setdefault(word, Counter())[following] += 1
    return model


def chances(model: Model, word: str) -> dict[str, float]:
    """Return each possible next word with its chance (together they make 1). A word never seen gives {}."""
    counts = model.get(word, Counter())
    total = sum(counts.values())
    return {following: times / total for following, times in counts.items()}


def pick(options: dict[str, float], temperature: float, rng: random.Random) -> str:
    """Choose one of `options` (word: chance), using the chance machine `rng`.

    Temperature 0 always takes the most likely word (the first one, if several are equal). 1 uses the chances as they
    are. Lower makes likely words likelier, higher gives rare words more of a turn.
    """
    if temperature == 0:
        return max(options, key=lambda word: options[word])
    top = max(options.values())
    weights = [(chance / top) ** (1 / temperature) for chance in options.values()]
    return rng.choices(list(options), weights)[0]


def write(model: Model, start: str, temperature: float, rng: random.Random, limit: int = 20) -> str:
    """Return a sentence that begins with the word `start`.

    It goes on until a full stop, until no next word is known, or until it has `limit` words.
    """
    words = [start]
    while len(words) < limit:
        options = chances(model, words[-1])
        if not options:
            break
        following = pick(options, temperature, rng)
        if following == ".":
            break
        words.append(following)
    return " ".join(words) + "."


def main() -> None:
    with open("umoja.txt", encoding="utf-8") as file:
        model = train(file.read())
    start = sys.argv[1].lower() if len(sys.argv) > 1 else "mama"
    print(f"After '{start}': {dict(model.get(start, {}))}")
    for temperature in (0, 0.5, 1, 2):
        print(f"\nTemperature {temperature}:")
        for seed in range(4):
            print("  " + write(model, start, temperature, random.Random(seed)))


if __name__ == "__main__":
    main()
