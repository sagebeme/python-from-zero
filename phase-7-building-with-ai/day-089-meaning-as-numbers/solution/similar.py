"""How alike are two texts? Ask an embedding model for numbers, then compare the numbers."""

import math
import os

from openai import OpenAI

QUESTION = "Is there a penalty for coming late?"
TEXTS = [
    "A member who comes late pays a fine of 50 shillings.",
    "A loan costs 10 percent of the amount borrowed, once.",
    "We meet on the second Saturday of each month at 2 pm.",
]


def dot(a: list[float], b: list[float]) -> float:
    """Return the sum of the products: first times first, plus second times second, and so on.

    Raises ValueError if the lists don't have the same length.
    """
    return sum(x * y for x, y in zip(a, b, strict=True))


def length(a: list[float]) -> float:
    """Return the length of the arrow: the square root of dot(a, a)."""
    return math.sqrt(dot(a, a))


def similarity(a: list[float], b: list[float]) -> float:
    """Return the cosine similarity of `a` and `b`: dot(a, b) divided by both lengths.

    If one of them has length 0, there's no direction to compare: return 0.0.
    """
    lengths = length(a) * length(b)
    if lengths == 0:
        return 0.0
    return dot(a, b) / lengths


def embed(client: OpenAI, model: str, texts: list[str]) -> list[list[float]]:
    """Ask the embedding model for all the texts in ONE call. Return one list of numbers for each, in order."""
    answer = client.embeddings.create(model=model, input=texts)
    return [item.embedding for item in answer.data]


def closest(wanted: list[float], others: list[list[float]]) -> int:
    """Return the index of the list in `others` that is most like `wanted`. Raises ValueError if there are none."""
    scores = [similarity(wanted, other) for other in others]
    return scores.index(max(scores))


def main() -> None:
    """Compare one question with three rules."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    question, *others = embed(client, os.environ["AI_EMBED_MODEL"], [QUESTION, *TEXTS])
    print(f"Each text became {len(question)} numbers.")
    print(QUESTION)
    for text, numbers in zip(TEXTS, others, strict=True):
        print(f"  {similarity(question, numbers):.2f}  {text}")
    print(f"Closest: {TEXTS[closest(question, others)]}")


if __name__ == "__main__":
    main()
