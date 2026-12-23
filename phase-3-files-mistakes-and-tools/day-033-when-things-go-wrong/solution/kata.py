def first_number(texts):
    """Return the first text in the list that is a whole number, as an int. Return None if there's none."""
    for text in texts:
        try:
            return int(text)
        except ValueError:
            continue
    return None
