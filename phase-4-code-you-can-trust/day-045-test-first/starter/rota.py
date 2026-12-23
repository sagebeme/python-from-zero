"""Who hosts the next meeting? There's a mistake in here. Write a test that shows it before you mend it."""


def next_host(hosts, last):
    """Return the name that comes after `last` in the list `hosts`. After the last name comes the first again."""
    return hosts[hosts.index(last) + 1]
