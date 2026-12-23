def transcript(messages: list[dict]) -> str:
    """Return the conversation as text: a line `Member: ...` or `Umoja: ...` for each message, without the system's."""
    names = {"user": "Member", "assistant": "Umoja"}
    return "\n".join(f"{names[m['role']]}: {m['content']}" for m in messages if m["role"] in names)
