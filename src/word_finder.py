from typing import Counter


def find_longest_word(letters: list[str], dictionary: list[str]):
    for word in dictionary:  # już posortowany
        if can_build(word, letters):
            return word

def load_dictionary(path: str):
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
    
def can_build(word: str, letters: list[str]) -> bool:
    word_count = Counter(word)
    letters_count = Counter(letters)

    for char, needed in word_count.items():
        if letters_count[char] < needed:
            if letters_count["JOKER"] >= needed - letters_count[char]:
                letters_count["JOKER"] -= needed - letters_count[char]
            else:
                return False
    return True