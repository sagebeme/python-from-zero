"""Who hosts the next meeting? There was a mistake in here. test_rota.py shows it."""


def next_host(hosts, last):
    """Return the name that comes after `last` in the list `hosts`. After the last name comes the first again."""
    return hosts[(hosts.index(last) + 1) % len(hosts)]
