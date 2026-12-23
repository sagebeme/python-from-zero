"""Know what a call to an AI will cost before you send it, and stop at a limit."""

import sys
from decimal import Decimal

from openai import OpenAI

Message = dict[str, str]
MILLION = 1_000_000


class OverBudget(Exception):
    """The call was not sent, because it could cost more than what's left."""


def estimate_tokens(messages: list[Message]) -> int:
    """Return a rough number of tokens for `messages`, rounded up.

    For each message: one token for every 4 characters of its content, a started 4 counting as a whole one, and 4 more
    for the message itself.
    """
    return sum((len(message["content"]) + 3) // 4 + 4 for message in messages)


def fits(messages: list[Message], max_answer: int, context: int) -> bool:
    """Return True if `messages` (estimated) and an answer of `max_answer` tokens fit in `context` tokens together."""
    return estimate_tokens(messages) + max_answer <= context


def cost(tokens_in: int, tokens_out: int, price_in: Decimal, price_out: Decimal) -> Decimal:
    """Return the exact price of a call. `price_in` and `price_out` are the prices of a million tokens."""
    return (tokens_in * price_in + tokens_out * price_out) / MILLION


class Budget:
    """Keeps count of what calls have cost, and refuses the call that could go over `limit`."""

    def __init__(self, limit: Decimal, price_in: Decimal, price_out: Decimal):
        self.limit = limit
        self.price_in = price_in
        self.price_out = price_out
        self.spent = Decimal(0)

    def ask(self, client: OpenAI, model: str, messages: list[Message], max_answer: int) -> str:
        """Send `messages`, add the real cost to `spent`, and return the answer's text.

        Before sending, estimates the most it could cost: the estimated tokens in, and `max_answer` tokens out.
        Raises OverBudget, without sending anything, if that and `spent` together are more than `limit`.
        If the service doesn't say how many tokens were used, that highest cost is counted.
        """
        at_most = cost(estimate_tokens(messages), max_answer, self.price_in, self.price_out)
        if self.spent + at_most > self.limit:
            raise OverBudget(f"this call could cost {at_most:f}, and only {self.limit - self.spent:f} is left")
        answer = client.chat.completions.create(model=model, messages=messages, max_completion_tokens=max_answer)
        used = answer.usage
        if used is None:
            self.spent += at_most
        else:
            self.spent += cost(used.prompt_tokens, used.completion_tokens, self.price_in, self.price_out)
        return answer.choices[0].message.content or ""


def main() -> None:
    from ask import connect

    # Made-up prices, in dollars for a million tokens. Put in the real ones from your service's price page.
    budget = Budget(limit=Decimal(sys.argv[1]), price_in=Decimal("0.50"), price_out=Decimal("2.00"))
    client, model = connect()
    questions = ["What is a chama?", "Can I borrow 9000?", "When is the next meeting?"]
    for question in questions:
        try:
            print(budget.ask(client, model, [{"role": "user", "content": question}], max_answer=100))
        except OverBudget as problem:
            print(f"Not sent: {problem}")
        print(f"  spent so far: ${budget.spent:f}")


if __name__ == "__main__":
    main()
