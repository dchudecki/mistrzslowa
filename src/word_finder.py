from typing import Counter

from utils.letters_utils import CONSONANTS, OGONKI, VOWELS


def find_longest_word(letters: list[str], dictionary: list[str]):
    for word in dictionary:  # już posortowany
        if can_build(word, letters):
            return word
        
def find_longest_words(letters: list[str], dictionary: list[str]):
    longest_words = []
    max_length = 0
    for word in dictionary:  # już posortowany
        if can_build(word, letters):
            if len(word) > max_length:
                longest_words = [word]
                max_length = len(word)
            elif len(word) == max_length:
                longest_words.append(word)
            else:
                return longest_words
    return longest_words


def load_dictionary(path: str):
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]
    
def can_build(word: str, letters: list[str]) -> bool:
    word_count = Counter(word)
    letters_count = Counter(letters)

    for char, needed in word_count.items():
        if letters_count[char] < needed:
            if letters_count["OGONEK"] and char in OGONKI and letters_count[OGONKI[char]]:
                if needed <= letters_count[OGONKI[char]] and needed <= letters_count["OGONEK"]:
                    letters_count["OGONEK"] -= needed
                    letters_count[OGONKI[char]] -= needed
                    continue
                else:
                    min_used = min(letters_count["OGONEK"], letters_count[OGONKI[char]])
                    needed -= min_used
                    letters_count["OGONEK"] -= min_used
                    letters_count[OGONKI[char]] -= min_used
            if char in CONSONANTS:
                if letters_count["JOKER_S"] >= needed - letters_count[char]:
                    letters_count["JOKER_S"] -= needed - letters_count[char]
                    continue
            elif char in VOWELS:
                if letters_count["JOKER_V"] >= needed - letters_count[char]:
                    letters_count["JOKER_V"] -= needed - letters_count[char]
                    continue
            if letters_count["JOKER"] >= needed - letters_count[char]:
                letters_count["JOKER"] -= needed - letters_count[char]
            else:
                return False
    return True