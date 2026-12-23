"""Answer members' questions from the chama's rules, and show which rule the answer comes from."""

import os
import re
from dataclasses import dataclass

from openai import OpenAI
from search import build_index, load_rules, search

SYSTEM = """You answer questions from members of Umoja, a savings group in Kisumu.
Use only the rules you are given. After each fact, write the number of its rule in square brackets, like [4].
If the rules don't answer the question, say that you don't know.
Answer in one or two short sentences."""


@dataclass
class Answer:
    """What the assistant said, and the rules it named, as dictionaries with `number` and `text`."""

    text: str
    sources: list[dict]


def build_messages(question: str, found: list[dict]) -> list[dict]:
    """Return two messages: SYSTEM, and one from the user with the found rules and the question.

    The user's message looks like this:

        Rules:
        [5] Loans. A member may borrow ...
        [6] Interest. A loan costs ...

        Question: How much can I borrow?
    """


def named_sources(text: str, found: list[dict]) -> list[dict]:
    """Return the rules from `found` whose number the text names as [n], in the order it names them.

    Each rule comes once. A number that isn't in `found` is left out: the model can't have read that rule.
    """


def ask(client: OpenAI, model: str, index: dict, question: str, k: int = 3) -> Answer:
    """Search for the `k` best rules, send them with the question, and return the answer with its sources."""


def show(answer: Answer) -> str:
    """Return the answer's text, and under it a line `  Rule 5: Loans. ...` for each source.

    Without any source, the line under it is: `  (No source. Check this with Njeri.)`
    """


def main() -> None:
    """Answer questions until you press Enter on an empty line."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    index = build_index(client, os.environ["AI_EMBED_MODEL"], load_rules())
    while question := input("Ask> ").strip():
        print(show(ask(client, os.environ["AI_MODEL"], index, question)))


if __name__ == "__main__":
    main()
