import re


def hide_codes(text: str) -> str:
    """Return `text` with every M-Pesa code replaced by [code].

    A code is a word of exactly 10 characters, only capital letters and digits, with at least one of each.
    """
    for word in re.findall(r"\b[A-Z0-9]{10}\b", text):
        if not word.isdigit() and not word.isalpha():
            text = re.sub(rf"\b{word}\b", "[code]", text)
    return text
