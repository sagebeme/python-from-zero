def escape(text: str) -> str:
    """Make `text` safe to put in a page: & < > " and ' become &amp; &lt; &gt; &quot; and &#39;"""
    text = text.replace("&", "&amp;")
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    return text.replace('"', "&quot;").replace("'", "&#39;")
