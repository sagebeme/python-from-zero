"""Read a requirements file, and compare versions."""


def clean_name(name):
    """Return a package's name in one spelling: small letters, and - instead of _. "My_Pack " gives "my-pack"."""
    return name.strip().lower().replace("_", "-")


def read_requirements(filename):
    """Return a dictionary: each package's clean name, and its pinned version as text.

    Only lines like "requests==2.34.2" count. A comment after them is left out. All other lines are skipped.
    """
    needs = {}
    with open(filename, encoding="utf-8") as file:
        for line in file:
            line = line.split("#")[0]
            if "==" in line:
                name, version = line.split("==")
                needs[clean_name(name)] = version.strip()
    return needs


def version_key(version):
    """Return the version as a tuple of ints, for comparing: "3.1.10" gives (3, 1, 10)."""
    return tuple([int(part) for part in version.split(".")])


def to_install(needs, installed):
    """Return the lines still to install, sorted: packages that are missing, or installed in another version.

    Both are dictionaries, name to version. The lines look like "requests==2.34.2".
    """
    lines = []
    for name, version in needs.items():
        if installed.get(name) != version:
            lines.append(f"{name}=={version}")
    return sorted(lines)
