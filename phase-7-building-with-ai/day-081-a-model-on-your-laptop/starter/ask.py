"""Ask a language model a question. Which model, and where it runs, comes from the settings."""

import os
from urllib.parse import urlsplit

import openai
from openai import OpenAI


def connect() -> tuple[OpenAI, str]:
    """Return a client for the AI service in the settings, and the name of the model to use.

    Reads AI_BASE_URL, AI_API_KEY and AI_MODEL from the environment.
    """


def ask(client: OpenAI, model: str, question: str) -> str:
    """Send `question` to `model` as one message from the user, and return the text of the answer."""


def stays_here(base_url: str) -> bool:
    """Return True if the address `base_url` is this computer itself, so that nothing you type is sent away."""


def main() -> None:
    client, model = connect()
    address = os.environ["AI_BASE_URL"]
    print(f"Model: {model}")
    if stays_here(address):
        print("The address is this computer.")
    else:
        print(f"Your words go to {urlsplit(address).hostname}. Made-up data only!")
    print("Ask something. Just press Enter to stop.")
    while question := input("> ").strip():
        try:
            print(ask(client, model, question))
        except openai.OpenAIError as error:
            print(f"That didn't work: {error}")


if __name__ == "__main__":
    main()
