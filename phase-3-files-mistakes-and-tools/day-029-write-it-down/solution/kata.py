def count_speakers(filename):
    """Return a dictionary: each speaker's name, and how many lines they have in the minutes.

    A speaker's line looks like "Halima: can I borrow?". Lines without ": " don't count.
    """
    counts = {}
    with open(filename, encoding="utf-8") as file:
        for line in file:
            if ": " in line:
                name = line.split(": ")[0]
                counts[name] = counts.get(name, 0) + 1
    return counts
