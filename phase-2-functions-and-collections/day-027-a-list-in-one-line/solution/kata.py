def handshakes(names):
    """Return a list of tuples: every pair of names once, the one who's earlier in the list first."""
    pairs = []
    for index, first in enumerate(names):
        for second in names[index + 1 :]:
            pairs.append((first, second))
    return pairs
