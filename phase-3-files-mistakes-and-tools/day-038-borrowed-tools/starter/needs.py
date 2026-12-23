"""Read a requirements file, and compare versions."""


def clean_name(name):
    """Return a package's name in one spelling: small letters, and - instead of _. "My_Pack " gives "my-pack"."""


def read_requirements(filename):
    """Return a dictionary: each package's clean name, and its pinned version as text.

    Only lines like "requests==2.34.2" count. A comment after them is left out. All other lines are skipped.
    """


def version_key(version):
    """Return the version as a tuple of ints, for comparing: "3.1.10" gives (3, 1, 10)."""


def to_install(needs, installed):
    """Return the lines still to install, sorted: packages that are missing, or installed in another version.

    Both are dictionaries, name to version. The lines look like "requests==2.34.2".
    """
