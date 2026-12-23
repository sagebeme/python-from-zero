"""An assistant that says "I don't know": when the search finds nothing close, or the quote isn't in the rule."""

import json
import os
from dataclasses import dataclass
from pathlib import Path

from openai import OpenAI
from pydantic import BaseModel, ValidationError
from search import build_index, load_rules, search

MINIMUM = 0.3
DONT_KNOW = "I don't know. The rules I found don't answer that. Please ask Njeri."
SYSTEM = """You answer questions from members of Umoja, a savings group in Kisumu. Use only the rules you are given.
Reply with JSON:
- "answer": one or two short sentences
- "rule": the number of the rule you used
- "quote": the words from that rule that prove your answer, copied exactly
If the rules don't answer the question, use null for "rule" and "quote"."""


class Reply(BaseModel):
    """What the model must send back."""

    answer: str
    rule: int | None
    quote: str | None


@dataclass
class Answer:
    """What the member sees. `rule` is None when the assistant doesn't know, and `why` says why, for you."""

    text: str
    rule: int | None = None
    quote: str = ""
    why: str = ""


def count_mistakes(minimum: float, answerable: list[float], unanswerable: list[float]) -> tuple[int, int]:
    """Return two counts for this minimum: questions wrongly refused, and questions wrongly let through.

    `answerable` holds the best search score of questions the rules do answer, `unanswerable` of the others.
    A question is let through when its score is at least the minimum.
    """
    refused = sum(score < minimum for score in answerable)
    let_through = sum(score >= minimum for score in unanswerable)
    return refused, let_through


def tidy(text: str) -> str:
    """Return the text in small letters, with single spaces and plain quotes, so that only the words matter."""
    text = text.replace("’", "'").replace("“", '"').replace("”", '"')
    return " ".join(text.lower().split())


def quote_is_there(quote: str, rule_text: str) -> bool:
    """Return True if the quote really stands in the rule. Capitals and extra spaces don't matter (use tidy).

    A quote of fewer than three words proves nothing: return False.
    """
    quote = tidy(quote)
    return len(quote.split()) >= 3 and quote in tidy(rule_text)


def ask_model(client: OpenAI, model: str, question: str, found: list[dict]) -> Reply:
    """Send the rules and the question, and return the model's reply. Raises ValidationError if it isn't valid."""
    lines = "\n".join(f"[{rule['number']}] {rule['text']}" for rule in found)
    schema = {"name": "reply", "schema": Reply.model_json_schema()}
    answer = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"Rules:\n{lines}\n\nQuestion: {question}"},
        ],
        response_format={"type": "json_schema", "json_schema": schema},
    )
    return Reply.model_validate_json(answer.choices[0].message.content or "")


def ask(client: OpenAI, model: str, index: dict, question: str, minimum: float = MINIMUM) -> Answer:
    """Answer from the rules, or return an Answer with the text DONT_KNOW and the reason in `why`.

    The reasons, in this order:
    "nothing close"      no rule has a score of at least `minimum`. The model isn't asked at all
    "broken reply"       the reply isn't what we asked for (ValidationError)
    "model doesn't know" the reply names no rule
    "wrong rule"         the reply names a rule that wasn't sent
    "quote not found"    the quote doesn't stand in that rule
    """
    found = [rule for rule in search(client, index, question) if rule["score"] >= minimum]
    if not found:
        return Answer(DONT_KNOW, why="nothing close")
    try:
        reply = ask_model(client, model, question, found)
    except ValidationError:
        return Answer(DONT_KNOW, why="broken reply")
    if reply.rule is None:
        return Answer(DONT_KNOW, why="model doesn't know")
    texts = {rule["number"]: rule["text"] for rule in found}
    if reply.rule not in texts:
        return Answer(DONT_KNOW, why="wrong rule")
    if not quote_is_there(reply.quote or "", texts[reply.rule]):
        return Answer(DONT_KNOW, why="quote not found")
    return Answer(reply.answer, reply.rule, reply.quote or "")


def main() -> None:
    """Show what each minimum would do, then answer questions until you press Enter on an empty line."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    index = build_index(client, os.environ["AI_EMBED_MODEL"], load_rules())
    questions = json.loads(Path("questions.json").read_text(encoding="utf-8"))
    scores = {kind: [search(client, index, q, k=1)[0]["score"] for q in qs] for kind, qs in questions.items()}
    print("minimum  wrongly refused  wrongly let through")
    for minimum in (0.1, 0.2, 0.3, 0.4, 0.5):
        refused, let_through = count_mistakes(minimum, scores["answerable"], scores["unanswerable"])
        print(f"{minimum:7}  {refused:15}  {let_through:19}")
    while question := input("Ask> ").strip():
        answer = ask(client, os.environ["AI_MODEL"], index, question)
        print(answer.text)
        print(f'  Rule {answer.rule}: "{answer.quote}"' if answer.rule else f"  (for you: {answer.why})")


if __name__ == "__main__":
    main()
