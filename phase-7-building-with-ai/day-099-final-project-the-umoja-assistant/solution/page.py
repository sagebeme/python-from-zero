"""Turn the assistant's text into safe HTML."""

import re
from html import escape

from markupsafe import Markup


def to_html(text: str) -> Markup:
    """Return the text as safe HTML, with each [5] as a link to the rule under the answer: <a href="#rule-5">[5]</a>.

    Escape first, then add the links (Day 91). Markup tells the template: this text is already safe, show it as it is.
    So never put anything into Markup that you haven't escaped.
    """
    return Markup(re.sub(r"\[(\d+)\]", r'<a href="#rule-\1">[\1]</a>', escape(text)))
