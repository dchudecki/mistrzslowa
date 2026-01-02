import morfeusz2

morfeusz = morfeusz2.Morfeusz()

def is_noun_nom_sg_or_pl(word: str) -> bool:
    analyses = morfeusz.analyse(word)

    for _, _, interpretation in analyses:
        tag = interpretation[2]  # np. subst:pl:nom:m3

        if tag.startswith("subst"):
            if (":sg:" in tag or ":pl:" in tag) and ":nom:" in tag:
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
# filter_nouns("input.txt", "rzeczowniki.txt")
sort_words_and_save("rzeczowniki.txt", "sorted_rzeczowniki.txt")
