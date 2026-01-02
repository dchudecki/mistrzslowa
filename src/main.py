from word_finder import find_longest_word, find_longest_words, load_dictionary
from game import Game

DICTIONARY_PATH = "data/sorted_rzeczowniki.txt"

def main():
    print("---- Gra MISTRZ SŁOWA ----!")

    dictionary = load_dictionary(DICTIONARY_PATH)

    game = Game()
    game.play()

    letters = game.get_letters()
    print("Wylosowane litery:", letters)

    best = find_longest_words(letters, dictionary)

    if best:
        print("Najdłuższe słowa:", best)
        print("Długość:", len(best[0]))
    else:
        print("Nie da się ułożyć żadnego słowa.")

if __name__ == "__main__":
    main()