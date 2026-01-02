def find_longest_word(letters):
    with open('data/dictionary.txt', 'r') as file:
        valid_words = {word.strip() for word in file.readlines()}

    longest_word = ""
    for word in valid_words:
        if can_form_word(word, letters) and len(word) > len(longest_word):
            longest_word = word

    return longest_word

def can_form_word(word, letters):
    letter_count = {letter: letters.count(letter) for letter in set(letters)}
    for letter in word:
        if letter not in letter_count or letter_count[letter] < word.count(letter):
            return False
    return True