def count_speakers(filename):
    """Return a dictionary: each speaker's name, and how many lines they have in the minutes.

    A speaker's line looks like "Halima: can I borrow?". Lines without ": " don't count.
    """
