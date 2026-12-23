def box(text):
    """Print the text in a frame of +, - and |, with one space on each side of the text."""
    line = "-" * (len(text) + 2)
    print(f"+{line}+")
    print(f"| {text} |")
    print(f"+{line}+")
