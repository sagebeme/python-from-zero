"""Two of Umoja's money rules. This file is right. You don't change it, you test it."""


def fine_for(attendance):
    """Return the fine in shillings for one meeting.

    `attendance` is "present" (0), "late" (50), "absent" (100), or "told" for a member who
    was away but told the secretary (0).
    """
    fines = {"present": 0, "late": 50, "absent": 100, "told": 0}
    return fines[attendance]


def still_owed(months, paid):
    """Return what a member still owes after `months` meetings of 500 shillings, having paid `paid`.

    Someone who has paid too much owes 0, never less.
    """
    return max(0, months * 500 - paid)
