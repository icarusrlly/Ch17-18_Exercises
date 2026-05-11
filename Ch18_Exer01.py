def uses_none(word, forbidden):
    return set(word.lower()).isdisjoint(forbidden.lower())
