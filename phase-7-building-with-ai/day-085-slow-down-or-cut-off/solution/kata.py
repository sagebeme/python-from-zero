def waits(tries: int, longest: int) -> list[int]:
    """Return the seconds to wait between `tries` tries: 1, 2, 4, 8..., but never more than `longest`.

    There's no wait after the last try, so the list has one number fewer than there are tries.
    """
    return [min(2**number, longest) for number in range(tries - 1)]
