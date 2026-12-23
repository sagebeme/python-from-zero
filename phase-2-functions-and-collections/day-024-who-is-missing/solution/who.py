def missing(members, present):
    """Return the set of members who aren't in `present`. Both parameters are lists."""
    return set(members) - set(present)


def every_time(october, november, december):
    """Return the set of names that are in all three lists."""
    return set(october) & set(november) & set(december)


def signed_twice(signed_in):
    """Return True if any name is in the list more than once, otherwise False."""
    return len(set(signed_in)) < len(signed_in)


def without_doubles(names):
    """Return a new list with each name once, in the order in which they first came."""
    seen = set()
    result = []
    for name in names:
        if name not in seen:
            seen.add(name)
            result.append(name)
    return result
