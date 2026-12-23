from similar import similarity


def odd_one_out(vectors: list[list[float]]) -> int:
    """Return the index of the list that is least like the others: the smallest total similarity to all of them."""
    totals = []
    for i, vector in enumerate(vectors):
        others = vectors[:i] + vectors[i + 1 :]
        totals.append(sum(similarity(vector, other) for other in others))
    return totals.index(min(totals))
