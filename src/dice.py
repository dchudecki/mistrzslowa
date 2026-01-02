import random

class DiceSet:
    def __init__(self):
        self.consonant_dice = [
            ['B','J','R','F','H','W'],
            ['C','K','S','J','N','T'],
            ['D','L','T','K','P','G'],
            ['F','M','B','L','Z','JOKER'],
            ['G','N','Z','M','S','R'],
            ['H','P','N','C','D','JOKER'],
        ]

        self.vowel_dice = [
            ['A','E','I','O','U','Y'],
            ['A','E','I','O','U','Y'],
        ]

        self.special_dice = [
            ['JOKER','JOKER_S','JOKER_V','OGONEK'],
            ['JOKER','JOKER_S','JOKER_V','OGONEK'],
        ]

    def roll(self):
        letters = []

        for die in self.consonant_dice + self.vowel_dice + self.special_dice:
            letters.append(random.choice(die))

        return letters