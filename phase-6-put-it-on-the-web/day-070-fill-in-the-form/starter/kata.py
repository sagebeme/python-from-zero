from urllib.parse import unquote_plus


def read_form(body: str) -> dict[str, str]:
    """Turn the text a browser sends for a form into a dictionary.

    read_form("name=Juma+Ali&phone=0700000113") returns {"name": "Juma Ali", "phone": "0700000113"}.
    """
