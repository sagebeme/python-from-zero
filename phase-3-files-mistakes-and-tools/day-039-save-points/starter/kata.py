LAZY = ["update", "changes", "fix", "stuff", "wip"]


def message_problem(subject):
    """Return what's wrong with the first line of a commit message, or None if it's fine.

    "empty": nothing but spaces. "too long": more than 50 characters. "says nothing": only one of the words in LAZY,
    in any mix of capitals, with or without a dot at the end.
    """
