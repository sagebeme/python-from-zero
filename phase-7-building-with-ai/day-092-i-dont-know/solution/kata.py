def kind_no(found: list[dict]) -> str:
    """Return a refusal that still helps: it names the titles of the nearest rules.

    A title is the text of a rule up to its first full stop. With rules 5 and 6 found:
        I'm not sure. These rules may help: Loans (5), Interest (6). Or ask Njeri.
    With nothing found:
        I don't know. Please ask Njeri.
    """
    if not found:
        return "I don't know. Please ask Njeri."
    titles = ", ".join(f"{rule['text'].split('.')[0]} ({rule['number']})" for rule in found)
    return f"I'm not sure. These rules may help: {titles}. Or ask Njeri."
