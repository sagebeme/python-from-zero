def winner(votes):
    """Return the name with the most votes, or None if there are no votes.

    `votes` is a list with one name for each vote. When equal, the one who was named first wins.
    """
    counts = {}
    for name in votes:
        counts[name] = counts.get(name, 0) + 1
    best = None
    most = 0
    for name, count in counts.items():
        if count > most:
            best = name
            most = count
    return best
