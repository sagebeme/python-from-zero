"""Search by meaning in the chama's rules."""

import json
import math
import os
import re
from pathlib import Path

from openai import OpenAI


def embed(client: OpenAI, model: str, texts: list[str]) -> list[list[float]]:
    """Return one list of numbers for each text, in the same order. (Day 89, ready-made.)"""
    answer = client.embeddings.create(model=model, input=texts)
    return [item.embedding for item in answer.data]


def similarity(a: list[float], b: list[float]) -> float:
    """Return the cosine similarity of two lists of numbers. (Day 89, ready-made.)"""
    lengths = math.hypot(*a) * math.hypot(*b)
    return sum(x * y for x, y in zip(a, b, strict=True)) / lengths if lengths else 0.0


def split_rules(text: str) -> list[dict]:
    """Cut the rules document into pieces, one for each numbered rule.

    Each piece is a dictionary: {"number": 3, "text": "Lateness. A member who ..."}. Lines without a number at the
    start, like the title, are left out.
    """
    return [{"number": int(number), "text": rule} for number, rule in re.findall(r"^(\d+)\. (.+)$", text, re.M)]


def build_index(client: OpenAI, model: str, rules: list[dict]) -> dict:
    """Return {"model": model, "pieces": [...]}: every rule with its numbers under "vector".

    All the rules are embedded in one call. The dictionaries in `rules` stay as they are.
    """
    vectors = embed(client, model, [rule["text"] for rule in rules])
    return {"model": model, "pieces": [{**rule, "vector": v} for rule, v in zip(rules, vectors, strict=True)]}


def save_index(index: dict, path: str) -> None:
    """Write the index to a JSON file."""
    Path(path).write_text(json.dumps(index), encoding="utf-8")


def load_index(path: str, model: str) -> dict:
    """Read an index from a JSON file.

    Raises ValueError if it was made with another model than `model`: numbers of two models can't be compared.
    """
    index = json.loads(Path(path).read_text(encoding="utf-8"))
    if index["model"] != model:
        raise ValueError(f"{path} was made with {index['model']}, not {model}. Build it again.")
    return index


def search(client: OpenAI, index: dict, question: str, k: int = 3) -> list[dict]:
    """Return the `k` pieces closest to the question, best first.

    Each is {"number": ..., "text": ..., "score": ...}. The question goes to the index's own model.
    """
    [wanted] = embed(client, index["model"], [question])
    found = [
        {"number": p["number"], "text": p["text"], "score": similarity(wanted, p["vector"])} for p in index["pieces"]
    ]
    return sorted(found, key=lambda piece: piece["score"], reverse=True)[:k]


def hit_rate(client: OpenAI, index: dict, questions: list[dict], k: int) -> float:
    """Return the share of questions (0.0 to 1.0) whose right rule is among the first `k` found.

    A question is {"question": "...", "rule": 3}. Raises ValueError if there are no questions.
    """
    if not questions:
        raise ValueError("There are no questions to measure with.")
    hits = 0
    for q in questions:
        numbers = [piece["number"] for piece in search(client, index, q["question"], k)]
        if q["rule"] in numbers:
            hits += 1
    return hits / len(questions)


def main() -> None:
    """Build or load the index, measure it, and answer searches until you press Enter on an empty line."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    model = os.environ["AI_EMBED_MODEL"]
    try:
        index = load_index("index.json", model)
    except (FileNotFoundError, ValueError):
        index = build_index(client, model, split_rules(Path("rules.md").read_text(encoding="utf-8")))
        save_index(index, "index.json")
    questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
    for k in (1, 3):
        print(f"Right rule in the first {k}: {hit_rate(client, index, questions, k):.0%} of {len(questions)} questions")
    while question := input("Search> ").strip():
        for piece in search(client, index, question):
            print(f"  {piece['score']:.2f}  Rule {piece['number']}: {piece['text']}")


if __name__ == "__main__":
    main()
