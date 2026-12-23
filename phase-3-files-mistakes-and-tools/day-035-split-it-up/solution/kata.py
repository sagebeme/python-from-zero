"""A countdown, to run or to import."""


def countdown(start):
    """Return the numbers from `start` down to 1 as a list. 3 gives [3, 2, 1]."""
    return list(range(start, 0, -1))


if __name__ == "__main__":
    for number in countdown(3):
        print(number)
    print("The meeting starts!")
