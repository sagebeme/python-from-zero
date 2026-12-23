def read_request(text: str) -> dict[str, object]:
    """Take a raw HTTP request apart. Return a dictionary with the keys method, path, headers and body.

    headers is a dictionary. Its names are in small letters, because HTTP doesn't care about capitals there.
    """
