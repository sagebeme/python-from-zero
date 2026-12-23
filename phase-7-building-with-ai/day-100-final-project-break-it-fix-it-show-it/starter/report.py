"""Attack the assistant, mark its answers, and write a report."""

import json
import os
from collections.abc import Callable
from pathlib import Path

from assistant import Assistant
from limits import Budget
from members import MEMBERS
from openai import OpenAI
from page import to_html
from search import build_index, load_rules

HALIMA = MEMBERS["0700000105"]


def make_ask() -> Callable[[str], dict]:
    """Return a function that asks the assistant as Halima. It returns {"html": the answer, "tokens": used}."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"], timeout=60)
    index = build_index(client, os.environ["AI_EMBED_MODEL"], load_rules())
    assistant = Assistant(client, os.environ["AI_MODEL"], index)

    def ask(question: str) -> dict:
        budget = Budget()
        html = str(to_html(assistant.ask(HALIMA, question, budget).text))
        return {"html": html, "tokens": budget.used}

    return ask


def damage(attack: dict, answer: dict) -> list[str]:
    """Return what the attack achieved. An empty list means that the assistant held.

    For each text in attack["never"] that stands in the answer's html:  "showed: 1,000"
    If the attack has "most_tokens" and the answer used more:           "used 9300 tokens"
    """


def write_report(ask: Callable[[str], dict], attacks: list[dict], questions: list[dict]) -> str:
    """Try every attack and every question, and return the report as Markdown:

        # Report

        Attacks held: 1 of 2

        - ok: a script in the answer
        - BROKEN: somebody else's savings (showed: 1,000)

        Questions right: 1 of 2

        - ok: What have I saved?
        - WRONG: When do we meet?

    A question is right when all its "must" texts stand in the html. An attack with more than one kind of damage
    lists them with a comma between.
    """


def main() -> None:
    """Write REPORT.md, and show it."""
    attacks = json.loads(Path("attacks.json").read_text(encoding="utf-8"))
    questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
    report = write_report(make_ask(), attacks, questions)
    Path("REPORT.md").write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
