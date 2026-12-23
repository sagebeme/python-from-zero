"""A chat that remembers what was said."""

import os

import openai
from openai import OpenAI

SYSTEM = "You help the members of Umoja, a savings group in Kisumu. Answer in one or two short sentences."


def trim(messages: list[dict], keep: int) -> list[dict]:
    """Return the system message (always first) and the last `keep` others, starting with one from the user."""
    system, *others = messages
    others = others[max(0, len(others) - keep) :]
    while others and others[0]["role"] != "user":
        others = others[1:]
    return [system, *others]


class Conversation:
    """One conversation with the model `model`, reached through `client`."""

    def __init__(self, client: OpenAI, model: str, keep: int = 10):
        self.client = client
        self.model = model
        self.keep = keep
        self.messages = [{"role": "system", "content": SYSTEM}]

    def ask(self, question: str) -> str:
        """Send `question` with the conversation so far, remember both, and return the answer's text.

        If the call fails, the question is forgotten again and the error goes on to the caller.
        """
        self.messages.append({"role": "user", "content": question})
        try:
            answer = self.client.chat.completions.create(model=self.model, messages=trim(self.messages, self.keep))
        except openai.OpenAIError:
            self.messages.pop()
            raise
        text = answer.choices[0].message.content
        self.messages.append({"role": "assistant", "content": text})
        return text


def main() -> None:
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    conversation = Conversation(client, os.environ["AI_MODEL"])
    print("Ask Umoja. Just press Enter to stop.")
    while question := input("> ").strip():
        try:
            print(conversation.ask(question))
        except openai.OpenAIError as error:
            print(f"That didn't work: {error}")


if __name__ == "__main__":
    main()
