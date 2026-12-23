"""Hide names and phone numbers before a text leaves the computer, and put them back in the answer."""

import os
import re
from dataclasses import dataclass

from openai import OpenAI

MEMBERS = ["Halima Yusuf", "Kevin Mutua", "Njeri Kamau", "Achieng Were"]
PHONE = re.compile(r"(?<!\d)(?:\+?254|0) ?\d{3}[ -]?\d{3}[ -]?\d{3}(?!\d)")
SYSTEM = "Write a short, friendly reminder for a savings group. Keep labels like [PERSON-1] exactly as they are."


@dataclass
class Task:
    """A job somebody wants to give to AI, as answers to five questions."""

    code_can_do_it: bool  # is there a rule or a sum that always gives the right answer?
    decides_about_a_person: bool  # does somebody get or lose something because of it?
    can_be_checked: bool  # would somebody notice a wrong answer?
    private_data: bool  # are there names, numbers or amounts of real people in it?
    leaves_the_computer: bool  # is the model a service on the internet?


def hide(text: str, members: list[str]) -> tuple[str, dict[str, str]]:
    """Return the text with labels instead of names and phone numbers, and a dictionary to put them back.

    A member's full name, or the first name alone, becomes [PERSON-1], [PERSON-2] ... Capitals don't matter. Members
    are numbered in the order of the list, counting only those who are in the text. The dictionary gives the full name.
    Phone numbers become [PHONE-1], [PHONE-2] ... in the order of the text. The same digits again get the same label.
    """
    labels = {}
    for member in members:
        pattern = rf"\b(?:{re.escape(member)}|{re.escape(member.split()[0])})\b"
        label = f"[PERSON-{len(labels) + 1}]"
        text, count = re.subn(pattern, label, text, flags=re.I)
        if count:
            labels[label] = member
    phones = []
    for phone in PHONE.findall(text):
        if phone not in phones:
            phones.append(phone)
    for number, phone in enumerate(phones, start=1):
        labels[f"[PHONE-{number}]"] = phone
        text = text.replace(phone, f"[PHONE-{number}]")
    return text, labels


def put_back(text: str, labels: dict[str, str]) -> str:
    """Return the text with every label replaced by what it stands for."""
    for label, value in labels.items():
        text = text.replace(label, value)
    return text


def ask_privately(client: OpenAI, model: str, text: str, members: list[str]) -> str:
    """Send the text with names and numbers hidden, and return the answer with them put back."""
    hidden, labels = hide(text, members)
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": hidden}]
    answer = client.chat.completions.create(model=model, messages=messages)
    return put_back(answer.choices[0].message.content or "", labels)


def advice(task: Task) -> str:
    """Return what to do with a task. The first line that fits decides:

    code can do it                         "Use plain code."
    it decides about a person              "A person decides. AI may only prepare."
    nobody would notice a wrong answer     "Don't use AI for this."
    private data leaves the computer       "Hide the private data, or use a model on your own computer."
    otherwise                              "AI is fine. Check its answers."
    """
    if task.code_can_do_it:
        return "Use plain code."
    if task.decides_about_a_person:
        return "A person decides. AI may only prepare."
    if not task.can_be_checked:
        return "Don't use AI for this."
    if task.private_data and task.leaves_the_computer:
        return "Hide the private data, or use a model on your own computer."
    return "AI is fine. Check its answers."


def main() -> None:
    """Show what leaves the computer, and what the treasurer sees."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    note = "Remind Kevin (0700000104) that 500 shillings are due on 9 January. Njeri takes the money."
    print("Sent:    ", hide(note, MEMBERS)[0])
    print("Answer:  ", ask_privately(client, os.environ["AI_MODEL"], note, MEMBERS))


if __name__ == "__main__":
    main()
