"""Rule 10: when is a decision valid?"""


def decide(members, present, agree):
    """Return what became of a vote: "passed", "not passed" or "too few present".

    `members` is how many members the group has, `present` how many came, and `agree` how many
    of those said yes. At least two thirds of all members must be present, or it's "too few present".
    Then more than half of those present must agree, or it's "not passed".

    Raises ValueError if more members agree than are present, more are present than the group has,
    or a number is less than 0.
    """
    if not 0 <= agree <= present <= members:
        raise ValueError(f"these numbers can't be right: {members} members, {present} present, {agree} agree")
    if present * 3 < members * 2:
        return "too few present"
    if agree * 2 > present:
        return "passed"
    return "not passed"
