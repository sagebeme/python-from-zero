def say(names):
    """Return the names as people say them: "Halima, Kevin and Njeri". For an empty list, return "nobody"."""
    if len(names) == 0:
        return "nobody"
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]
