from dice import DiceSet


class Game:
    def __init__(self):
        self.letters = []
        self.dice = DiceSet()   # ← Game MA zestaw kostek

    def start_game(self):
        user_input = input("Enter 10 letters (or press Enter to roll dice): ").strip().lower()

        if len(user_input) == 10:
            self.letters = list(user_input)
        else:
            print("Rolling dice...")
            self.letters = self.dice.roll()

    def get_letters(self):
        return self.letters

    def play(self):
        self.start_game()
        print("Letters:", self.letters)