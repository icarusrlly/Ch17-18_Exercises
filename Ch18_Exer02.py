from collections import Counter

def can_spell(letters, word):
    available = Counter(letters.lower())
    required = Counter(word.lower())

    return not (required - available)
