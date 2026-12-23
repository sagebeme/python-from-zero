"""Turn a member's message about a loan into checked data, with an AI."""

import json

from openai import OpenAI
from pydantic import BaseModel, ConfigDict, Field, ValidationError


class LoanRequest(BaseModel):
    """What the treasurer needs to know about a loan somebody asks for. None means: the message doesn't say."""

    model_config = ConfigDict(extra="forbid")  # a field we didn't ask for is a mistake

    member: str | None = Field(description="First name of the person who wants the loan. null if not said")
    amount: int | None = Field(ge=1, description="Whole shillings, digits only. null if not said")
    months: int | None = Field(ge=1, description="In how many months they'll pay it back. null if not said")
    purpose: str | None = Field(description="What the money is for, in a few words. null if not said")


class NoGoodAnswer(Exception):
    """The model's answer was still wrong after one repair."""


def response_format(form: type[BaseModel]) -> dict:
    """Return the `response_format` setting that asks for an answer in the shape of the Pydantic model `form`."""
    return {
        "type": "json_schema",
        "json_schema": {"name": form.__name__, "strict": True, "schema": form.model_json_schema()},
    }


def complaints(error: ValidationError) -> str:
    """Return what is wrong as text for the model: a line "field: problem" for each mistake.

    When the whole answer isn't JSON, there is no field, and the line starts with "answer".
    """
    lines = []
    for problem in error.errors():
        field = ".".join(str(part) for part in problem["loc"]) or "answer"
        lines.append(f"{field}: {problem['msg']}")
    return "\n".join(lines)


def instructions() -> str:
    """Return the system message. It contains the schema too, because that helps small models."""
    schema = json.dumps(LoanRequest.model_json_schema())
    return (
        "Read the member's message, which stands between <message> and </message>, and fill in the form. "
        "Use only what the message says. If something isn't there, write null. Don't guess. "
        f"Answer with JSON only, in this schema:\n{schema}"
    )


def extract(client: OpenAI, model: str, message: str) -> LoanRequest:
    """Return the loan request in `message`, checked by Pydantic.

    If the first answer is wrong, sends it back once, with the complaints, and asks for a better one.
    Raises NoGoodAnswer if the second answer is wrong too.
    """
    messages = [
        {"role": "system", "content": instructions()},
        {"role": "user", "content": f"<message>\n{message}\n</message>"},
    ]
    problems = ""
    for _ in range(2):
        answer = client.chat.completions.create(
            model=model, messages=messages, response_format=response_format(LoanRequest), temperature=0
        )
        text = answer.choices[0].message.content or ""
        try:
            return LoanRequest.model_validate_json(text)
        except ValidationError as error:
            problems = complaints(error)
        messages.append({"role": "assistant", "content": text})
        messages.append({"role": "user", "content": f"That has mistakes:\n{problems}\nSend the corrected JSON only."})
    raise NoGoodAnswer(problems)


def main() -> None:
    from ask import connect

    client, model = connect()
    print("Type a member's message about a loan. Just press Enter to stop.")
    while message := input("> ").strip():
        try:
            request = extract(client, model, message)
        except NoGoodAnswer as problem:
            print(f"A person has to read this one. {problem}")
        else:
            for field, value in request.model_dump().items():
                print(f"  {field}: {'(not said)' if value is None else value}")


if __name__ == "__main__":
    main()
