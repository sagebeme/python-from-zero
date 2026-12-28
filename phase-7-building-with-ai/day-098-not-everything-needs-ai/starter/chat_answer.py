"""An answer to check, for "Check your coding helper" in Day 98.

This is a made-up example, not a real AI tool's answer. Three mistakes were put in on purpose.
Everything below the imports is meant to replace PHONE and hide in private.py.
"""

import re

PHONE = re.compile(r"(?<!\d)(?:\+?254|0) ?\d{3} ?\d{3} ?\d{3}(?!\d)")
ID = re.compile(r"\b\d{8}\b")


def hide(text: str, members: list[str]) -> tuple[str, dict[str, str]]:
    """Return the text with labels instead of names, phone numbers and ID numbers, and a dictionary to put them back.

    A member's full name, or the first name alone, becomes [PERSON-1], [PERSON-2] ... Capitals don't matter. Members
    are numbered in the order of the list, counting only those who are in the text. The dictionary gives the full name.
    Phone numbers become [PHONE-1], [PHONE-2] ... in the order of the text. The same digits again get the same label.
    ID numbers become [ID-1], [ID-2] ... in the same way.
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
    ids = []
    for id_number in ID.findall(text):
        if id_number not in ids:
            ids.append(id_number)
    for number, id_number in enumerate(ids, start=1):
        labels[f"[ID-{number}]"] = id_number
        text = re.sub(rf"\b{id_number}\b", f"[ID-{number}]", text)
    return text, labels
