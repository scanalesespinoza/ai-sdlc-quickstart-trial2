import string


def is_pangram(text: str) -> bool:
    """Report whether text contains every ASCII letter a-z, ignoring case."""
    present = set(text)
    return all(c in present or c.upper() in present for c in string.ascii_lowercase)
