def log_line(why: str, tokens: int, question: str) -> str:
    """Return a line for the log that helps you and gives nobody away.

    It holds the reason ("fine" if `why` is empty), the tokens, and only the LENGTH of the question:
        why=no source tokens=310 question=22 letters
    """
    return f"why={why or 'fine'} tokens={tokens} question={len(question)} letters"
