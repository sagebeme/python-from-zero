"""Ask an AI, and stay calm when it's slow, busy, broken or cut off."""

import sys
import time
from collections.abc import Callable, Iterator

import openai
from openai import OpenAI

Message = dict[str, str]


class CutOff(Exception):
    """The answer reached the token limit, so its end is missing. What did arrive is in `text`."""

    def __init__(self, text: str):
        super().__init__("the answer was cut off")
        self.text = text


def worth_retrying(error: openai.OpenAIError) -> bool:
    """Return True if the same request could work a little later.

    That's so when there was no answer (no connection, or a timeout), for 429 (too many requests), and when the
    service itself is broken (500 and above). Everything else, like a wrong key, stays wrong.
    """
    if isinstance(error, openai.APIConnectionError):  # APITimeoutError is a kind of APIConnectionError
        return True
    return isinstance(error, openai.APIStatusError) and (error.status_code == 429 or error.status_code >= 500)


def wait_time(error: openai.OpenAIError, attempt: int) -> int:
    """Return how many seconds to wait after try number `attempt` (1, 2, 3...) failed with `error`.

    If the service sent a Retry-After header with a whole number, that's the answer. Otherwise 1, 2, 4, 8...
    """
    if isinstance(error, openai.APIStatusError):
        asked = error.response.headers.get("Retry-After", "")
        if asked.isdecimal():
            return int(asked)
    return 2 ** (attempt - 1)


def ask(
    client: OpenAI,
    model: str,
    messages: list[Message],
    tries: int = 3,
    max_answer: int = 500,
    sleep: Callable[[float], None] = time.sleep,
) -> str:
    """Return the model's answer. Tries up to `tries` times (1 or more), waiting with `sleep` in between.

    Raises the last error when all tries failed, or at once when trying again can't help.
    Raises CutOff when the answer reached `max_answer` tokens.
    """
    for attempt in range(1, tries + 1):
        try:
            answer = client.chat.completions.create(model=model, messages=messages, max_completion_tokens=max_answer)
            break
        except openai.OpenAIError as error:
            if attempt == tries or not worth_retrying(error):
                raise
            sleep(wait_time(error, attempt))
    choice = answer.choices[0]
    text = choice.message.content or ""
    if choice.finish_reason == "length":
        raise CutOff(text)
    return text


def stream(client: OpenAI, model: str, messages: list[Message], max_answer: int = 500) -> Iterator[str]:
    """Yield the answer piece by piece, as it arrives. Raises CutOff at the end if it reached `max_answer` tokens."""
    pieces = []
    finish = None
    for chunk in client.chat.completions.create(
        model=model, messages=messages, max_completion_tokens=max_answer, stream=True
    ):
        if not chunk.choices:  # some services end with a chunk that only holds numbers
            continue
        choice = chunk.choices[0]
        if choice.delta.content:
            pieces.append(choice.delta.content)
            yield choice.delta.content
        finish = choice.finish_reason or finish
    if finish == "length":
        raise CutOff("".join(pieces))


def main() -> None:
    from ask import connect

    client, model = connect(timeout=float(sys.argv[2]) if len(sys.argv) > 2 else 60)
    messages = [{"role": "user", "content": sys.argv[1]}]

    def tell_and_sleep(seconds: float) -> None:
        print(f"No luck. Trying again in {seconds} s.")
        time.sleep(seconds)

    try:
        print(ask(client, model, messages, sleep=tell_and_sleep))
        print("\nAnd once more, as a stream:")
        for piece in stream(client, model, messages):
            print(piece, end="", flush=True)
        print()
    except CutOff as cut:
        print(f"{cut.text}\n(The rest is missing: {cut}.)")
    except openai.OpenAIError as error:
        print(f"I gave up: {type(error).__name__}")


if __name__ == "__main__":
    main()
