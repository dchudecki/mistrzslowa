import random

class DiceSet:
    def __init__(self):
        self.consonant_dice = [
            ['L','N','R','S','T','Z'],
            ['L','N','R','S','T','D'],
            ['L','N','R','S','G','C'],
            ['L','N','R','Z','P','B'],
            ['S','T','Z','W','M','K'],
            ['F','H','J','D','G','C'],
        ]

        self.vowel_dice = [
            ['A','E','I','O','U','Y'],
            ['A','E','I','O','U','Y'],
        ]

        self.special_dice = [
            ['JOKER','JOKER_S','JOKER_V','OGONEK','REROLL','JOKER'],
            ['JOKER','JOKER_S','JOKER_V','OGONEK','REROLL','JOKER'],
        ]

    def roll(self):
        letters = []

        for die in self.consonant_dice + self.vowel_dice + self.special_dice:
            letters.append(random.choice(die))

        return letters