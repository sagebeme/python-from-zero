def to_amount(text):
    """Return the text as an int, or None if it isn't a whole number. Spaces around it don't matter."""
    try:
        return int(text)
    except ValueError:
        return None


def read_amounts(filename):
    """Return two lists: the file's good amounts as ints, and the lines that aren't numbers, as text.

    Empty lines are skipped. If there's no such file, the FileNotFoundError goes on to the caller.
    """
    good = []
    bad = []
    with open(filename, encoding="utf-8") as file:
        for line in file:
            text = line.strip()
            if text == "":
                continue
            try:
                amount = int(text)
            except ValueError:
                bad.append(text)
            else:
                good.append(amount)
    return good, bad


def report(filename):
    """Return one sentence about the file.

    "Total: KES 1,200", or "Total: KES 1,200 (2 lines were not numbers)",
    or "There is no file called box.txt" when it's missing.
    """
    try:
        good, bad = read_amounts(filename)
    except FileNotFoundError:
        return f"There is no file called {filename}"
    sentence = f"Total: KES {sum(good):,}"
    if bad:
        sentence = sentence + f" ({len(bad)} lines were not numbers)"
    return sentence
