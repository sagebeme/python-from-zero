"""Turn the assistant's text into safe HTML."""

import re

from markupsafe import Markup


def to_html(text: str) -> Markup:
    """Return the text as HTML, with each [5] as a link to the rule under the answer: <a href="#rule-5">[5]</a>."""
    return Markup(re.sub(r"\[(\d+)\]", r'<a href="#rule-\1">[\1]</a>', text))
