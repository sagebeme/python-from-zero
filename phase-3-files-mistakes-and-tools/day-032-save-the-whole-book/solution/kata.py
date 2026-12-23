def number_keys(book):
    """Return a new dictionary with the same values, whose keys are ints: {"12": "Musa"} gives {12: "Musa"}."""
    return {int(key): value for key, value in book.items()}
