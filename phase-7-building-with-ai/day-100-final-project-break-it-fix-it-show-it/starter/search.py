"""Search by meaning in the chama's rules. You wrote this on Day 90. Here it's ready-made: use it, don't change it."""

import math
import re
from pathlib import Path

from openai import OpenAI


def load_rules(path: str = "rules.md") -> list[dict]:
    """Return the numbered rules in the file as dictionaries with `number` and `text`."""
    text = Path(path).read_text(encoding="utf-8")
    return [{"number": int(n), "text": rule} for n, rule in re.findall(r"^(\d+)\. (.+)$", text, re.M)]


def embed(client: OpenAI, model: str, texts: list[str]) -> list[list[float]]:
    """Return one list of numbers for each text, in the same order."""
    answer = client.embeddings.create(model=model, input=texts)
    return [item.embedding for item in answer.data]


def similarity(a: list[float], b: list[float]) -> float:
    """Return how alike two lists of numbers are: 1 for the same direction, about 0 for nothing in common."""
    lengths = math.hypot(*a) * math.hypot(*b)
    return sum(x * y for x, y in zip(a, b, strict=True)) / lengths if lengths else 0.0


def build_index(client: OpenAI, model: str, rules: list[dict]) -> dict:
    """Return the rules with their numbers from the embedding model, and that model's name."""
    vectors = embed(client, model, [rule["text"] for rule in rules])
    return {"model": model, "pieces": [{**rule, "vector": v} for rule, v in zip(rules, vectors, strict=True)]}


def search(client: OpenAI, index: dict, question: str, k: int = 3) -> list[dict]:
    """Return the `k` rules closest to the question, best first, each with `number`, `text` and `score`."""
    [wanted] = embed(client, index["model"], [question])
    found = [
        {"number": p["number"], "text": p["text"], "score": similarity(wanted, p["vector"])} for p in index["pieces"]
    ]
    return sorted(found, key=lambda piece: piece["score"], reverse=True)[:k]
