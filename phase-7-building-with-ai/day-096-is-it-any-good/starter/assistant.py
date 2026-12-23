"""Day 91 and 92 in short form: the assistant we want to measure. Ready-made."""

import re
from collections.abc import Callable

from openai import OpenAI
from search import build_index, load_rules, search

SYSTEM = "Answer from these rules only, in one short sentence. Write the rule's number after it, like [4]."
DONT_KNOW = "I don't know. Please ask Njeri."


def make_assistant(client: OpenAI, model: str, embed_model: str, minimum: float) -> Callable[[str], dict]:
    """Return a function that takes a question and returns {"text": ..., "rule": the rule's number or None}.

    Rules that score under `minimum` aren't used. With none left, the answer is DONT_KNOW.
    """
    index = build_index(client, embed_model, load_rules())

    def ask(question: str) -> dict:
        found = [rule for rule in search(client, index, question) if rule["score"] >= minimum]
        if not found:
            return {"text": DONT_KNOW, "rule": None}
        rules = "\n".join(f"[{rule['number']}] {rule['text']}" for rule in found)
        messages = [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"Rules:\n{rules}\n\nQuestion: {question}"},
        ]
        reply = client.chat.completions.create(model=model, messages=messages, temperature=0)
        text = reply.choices[0].message.content or ""
        named = re.search(r"\[(\d+)\]", text)
        return {"text": text, "rule": int(named[1]) if named else None}

    return ask
