import re
from html import escape


def link_sources(text: str) -> str:
    """Return the text as safe HTML, with each [5] turned into a link to that rule: <a href="#rule-5">[5]</a>.

    Make the text safe first with html.escape, and add the links after that.
    """
    return re.sub(r"\[(\d+)\]", r'<a href="#rule-\1">[\1]</a>', escape(text))
