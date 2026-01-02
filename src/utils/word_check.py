from collections import Counter

def can_build(word: str, letters: list[str]) -> bool:
    return not (Counter(word) - Counter(letters))
