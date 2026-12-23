def to_amount(text):
    """Return the text as an int, or None if it isn't a whole number. Spaces around it don't matter."""


def read_amounts(filename):
    """Return two lists: the file's good amounts as ints, and the lines that aren't numbers, as text.

    Empty lines are skipped. If there's no such file, the FileNotFoundError goes on to the caller.
    """


def report(filename):
    """Return one sentence about the file.

    "Total: KES 1,200", or "Total: KES 1,200 (2 lines were not numbers)",
    or "There is no file called box.txt" when it's missing.
    """
