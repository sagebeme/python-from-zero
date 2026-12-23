def save_lines(filename, lines):
    """Write every text in `lines` to the file, each on its own line. What was in the file before is gone."""
    with open(filename, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


def read_lines(filename):
    """Return the file's lines as a list, without the line ends."""
    with open(filename, encoding="utf-8") as file:
        return [line.rstrip("\n") for line in file]


def add_line(filename, line):
    """Add one line at the end of the file, and keep everything that's already in it."""
    with open(filename, "a", encoding="utf-8") as file:
        file.write(line + "\n")
