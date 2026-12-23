def missing_vowels(word):
    """Return the set of the vowels a, e, i, o, u that aren't in `word`. Capitals count as small letters."""
    return set("aeiou") - set(word.lower())
