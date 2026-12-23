"""Mark an assistant's answers with code, and compare two versions of it."""

import json
import os
from collections.abc import Callable
from pathlib import Path

from assistant import make_assistant
from openai import OpenAI


def is_right(expected: dict, answer: dict) -> bool:
    """Return True if the answer is right.

    `expected` is {"question": ..., "rule": 5, "must": ["three times"]}. Right means: the answer names that rule, and
    every text in "must" stands in it (capitals don't matter). When "rule" is None, the rules don't answer the
    question, and right means: the answer names no rule and says "I don't know".
    """


def run_evals(ask: Callable[[str], dict], questions: list[dict]) -> dict[str, bool]:
    """Ask every question, and return right (True) or wrong (False) for each, by question.

    If `ask` raises any Exception, that question is wrong, and the others are still asked.
    """


def score(marks: dict[str, bool]) -> str:
    """Return the result with both numbers, like "7 of 10 (70%)". Raises ValueError if there are no marks."""


def compare(old: dict[str, bool], new: dict[str, bool]) -> dict[str, list[str]]:
    """Return {"fixed": [...], "broken": [...]}: questions wrong before and right now, and the other way round."""


def main() -> None:
    """Compare version A (no minimum) with version B (minimum 0.3)."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    models = os.environ["AI_MODEL"], os.environ["AI_EMBED_MODEL"]
    questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
    a = run_evals(make_assistant(client, *models, minimum=0.0), questions)
    b = run_evals(make_assistant(client, *models, minimum=0.3), questions)
    print("A, no minimum: ", score(a))
    print("B, minimum 0.3:", score(b))
    for kind, names in compare(a, b).items():
        for name in names:
            print(f"  {kind}: {name}")


if __name__ == "__main__":
    main()
