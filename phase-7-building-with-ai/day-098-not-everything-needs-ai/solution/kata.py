def right_by_group(marks: list[dict]) -> dict[str, float]:
    """Return the share of right answers (0.0 to 1.0) for each group.

    Each mark is a dictionary like {"group": "Kiswahili", "right": True}. Groups come in the order they first appear.
    """
    groups = {}
    for mark in marks:
        groups.setdefault(mark["group"], []).append(mark["right"])
    return {group: sum(rights) / len(rights) for group, rights in groups.items()}
