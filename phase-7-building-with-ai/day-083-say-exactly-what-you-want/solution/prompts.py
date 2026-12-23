"""Compare two ways of asking an AI to sort a message, by counting how many it gets right."""

import csv

from openai import OpenAI

LABELS = ("loan", "payment", "absence", "other")

SHORT = "What is this message about?"

# Shown to the model inside the instructions. None of them is in examples.csv, which is for testing.
SHOWN = [
    ("Could I get 3000 until March?", "loan"),
    ("Sent my contribution just now", "payment"),
    ("I won't make it this month", "absence"),
    ("Happy new year, everyone", "other"),
]


def load_examples(path: str) -> list[tuple[str, str]]:
    """Return the (text, right label) pairs in a CSV file."""
    with open(path, encoding="utf-8", newline="") as file:
        return [(row["text"], row["label"]) for row in csv.DictReader(file)]


def wrap(message: str) -> str:
    """Return `message` between the lines <message> and </message>.

    If the message itself contains one of these two marks, it is taken out, so nobody can close the box early.
    """
    inside = message.replace("<message>", "").replace("</message>", "")
    return f"<message>\n{inside}\n</message>"


def instructions(shown: list[tuple[str, str]]) -> str:
    """Return the careful instructions: the job, the labels, the form of the answer, and the examples in `shown`.

    Each example is its message, wrapped like the real one, and then a line "Answer: " with its label.
    """
    examples = "\n\n".join(f"{wrap(text)}\nAnswer: {label}" for text, label in shown)
    return f"""You sort the messages that members send to the secretary of a savings group.
The message stands between <message> and </message>.
Answer with exactly one of these words, in small letters, and nothing else: {", ".join(LABELS)}

loan: asking for a loan, or about paying one back
payment: money was sent, or asking if it arrived
absence: the person can't come to the meeting
other: everything else

Examples:

{examples}"""


def read_label(answer: str) -> str | None:
    """Return the label in the model's `answer`, or None if the answer isn't exactly one of LABELS.

    Capitals, spaces around it and a full stop at the end are forgiven. A whole sentence isn't.
    """
    label = answer.strip().removesuffix(".").lower()
    return label if label in LABELS else None


def label_all(client: OpenAI, model: str, system: str, messages: list[str]) -> list[str | None]:
    """Ask the model about each message, one call each, with `system` as instructions. Return its labels in order."""
    labels = []
    for message in messages:
        answer = client.chat.completions.create(
            model=model,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": wrap(message)}],
            temperature=0,
        )
        labels.append(read_label(answer.choices[0].message.content or ""))
    return labels


def score(labels: list[str | None], right: list[str]) -> int:
    """Return how many of `labels` are the same as the label at that place in `right`."""
    return sum(label == wanted for label, wanted in zip(labels, right, strict=True))


def main() -> None:
    from ask import connect

    client, model = connect()
    examples = load_examples("examples.csv")
    messages = [text for text, _ in examples]
    right = [label for _, label in examples]
    for name, system in (("Short", SHORT), ("Careful", instructions(SHOWN))):
        labels = label_all(client, model, system, messages)
        print(f"{name}: {score(labels, right)} of {len(right)} right")
        for message, label, wanted in zip(messages, labels, right, strict=True):
            if label != wanted:
                print(f"  {message!r} is {wanted}, it said {label or 'something else'}")


if __name__ == "__main__":
    main()
