import morfeusz2

morfeusz = morfeusz2.Morfeusz()

def is_noun_nom_sg_or_pl(word: str) -> bool:
    analyses = morfeusz.analyse(word)

    for _, _, interp in analyses:
        tag = interp[2]
        parts = tag.split(':')

        if parts[0] != 'subst':
            continue

        if not ('sg' in parts or 'pl' in parts):
            continue

        # ROZBIJAMY nom.acc.voc
        cases = parts[2].split('.')

        if 'nom' in cases:
            return True

    return False

def filter_nouns(input_file: str, output_file: str):
    result = set()

    with open(input_file, encoding="utf-8") as f:
        for line in f:
            word = line.strip().lower()
            if not word:
                continue

            if is_noun_nom_sg_or_pl(word):
                result.add(word)

    with open(output_file, "w", encoding="utf-8") as f:
        for word in sorted(result):
            f.write(word + "\n")

    print(f"Zapisano {len(result)} rzeczowników (lp/lm, mianownik) do {output_file}")

def sort_words_and_save(input_file, output_file):
    """Pobiera słowa z pliku, sortuje i zapisuje do nowego pliku"""
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            words = [word.strip() for word in f if word.strip() if len(word) <= 11]
        
        sorted_words = sorted(words, key=len, reverse=True)
        
        with open(output_file, "w", encoding="utf-8") as f:
            for word in sorted_words:
                f.write(f"{word.upper()}\n")
        
        print(f"Zapisano {len(sorted_words)} słów do pliku '{output_file}'")
    
    except FileNotFoundError:
        print(f"Błąd: Nie znaleziono pliku '{input_file}'!")
    
# ===== URUCHOMIENIE =====
filter_nouns("dictionary.txt", "rzeczowniki.txt")
sort_words_and_save("rzeczowniki.txt", "sorted_rzeczowniki.txt")
# print(is_noun_nom_sg_or_pl("miasto"))