"""An agent: the model and your tools in a loop, with a limit, and a person's yes before anything changes."""

import os
from collections.abc import Callable

from openai import OpenAI

from tools import Book, Tool, as_text, make_tools

SYSTEM = (
    "You help Mama Atieno, the treasurer of Umoja. Use the tools to look things up, one step at a time, and never do "
    "sums yourself. When you have what you need, answer in one or two short sentences."
)
Confirm = Callable[[str, dict], bool]


class TooManySteps(Exception):
    """The agent used all its steps without reaching an answer."""


def do_call(tools: dict[str, Tool], name: str, arguments: str, confirm: Confirm) -> dict:
    """Do what the model asked for, if it's allowed, and return the result.

    In this order:
    1. `name` isn't in `tools`: return {"error": "..."}.
    2. The arguments don't fit (tool.check raises ValueError): return {"error": "..."}.
    3. The tool changes something, and confirm(name, checked arguments) isn't True:
       return {"error": "The treasurer said no. Don't try again."}. Nothing has changed.
    4. Run the function. If it raises ValueError, return {"error": "..."}.
    """


def run_agent(
    client: OpenAI, model: str, tools: dict[str, Tool], question: str, confirm: Confirm, max_steps: int = 5
) -> str:
    """Let the model use the tools until it answers, and return the answer.

    One step is one request to the model. If the reply asks for tools, do them all and take another step. If it
    doesn't, its text is the answer. After `max_steps` steps without an answer, raise TooManySteps.
    """
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]


def ask_person(name: str, arguments: dict) -> bool:
    """Show exactly what would be done, and return True only if the person types yes."""
    details = ", ".join(f"{key} = {value}" for key, value in arguments.items())
    return input(f"  Do this? {name}: {details}. Type yes or no: ").strip().lower() == "yes"


def main() -> None:
    """Take jobs until you press Enter on an empty line."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    book = Book()
    while question := input("Ask> ").strip():
        try:
            print(run_agent(client, os.environ["AI_MODEL"], make_tools(book), question, ask_person))
        except TooManySteps as error:
            print(f"I stopped. {error}")
        print(f"  (Payments in the book: {book.payments})")


if __name__ == "__main__":
    main()
