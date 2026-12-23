def read_request(text: str) -> dict[str, object]:
    """Take a raw HTTP request apart. Return a dictionary with the keys method, path, headers and body.

    headers is a dictionary. Its names are in small letters, because HTTP doesn't care about capitals there.
    """
    head, _, body = text.partition("\r\n\r\n")
    first, *lines = head.split("\r\n")
    method, path, _ = first.split(" ")
    headers = {}
    for line in lines:
        name, _, value = line.partition(":")
        headers[name.strip().lower()] = value.strip()
    return {"method": method, "path": path, "headers": headers, "body": body}
