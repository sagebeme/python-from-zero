CONTRIBUTION = 500
LATE_FINE = 50


def expected(members, late):
    """Return what should come in: a contribution from each of the `members`, and a fine from each of the `late`."""
    return members * CONTRIBUTION + late * LATE_FINE


def box_after(box, members, late, spent):
    """Return what's in the box after a meeting: what was there, plus what came in, minus what was spent."""
    return box + expected(members, late) - spent
