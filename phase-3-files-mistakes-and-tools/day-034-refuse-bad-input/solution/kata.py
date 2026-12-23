def read_count(text, problems):
    """Return the text as an int. If it isn't a number, add the text to the list `problems`, and let the error go on."""
    try:
        return int(text)
    except ValueError:
        problems.append(text)
        raise
