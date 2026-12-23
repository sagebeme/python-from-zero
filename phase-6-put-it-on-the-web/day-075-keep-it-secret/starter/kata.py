import re


def tidy_log(text: str) -> str:
    """Mask every phone number in a piece of text, so that a log can be shown to somebody who helps.

    0700000105, 254700000105 and +254700000105 all become *******105. Longer and shorter numbers stay as they are.
    """
