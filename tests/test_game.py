import unittest
from src.game import Game

class TestGame(unittest.TestCase):
    def setUp(self):
        self.game = Game()

    def test_start_game(self):
        self.game.start_game()
        self.assertTrue(self.game.is_running)

    def test_user_input(self):
        self.game.user_input("abcdefg")
        self.assertEqual(self.game.letters, "abcdefg")

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            self.game.user_input("abc")  # Less than 7 letters

    def test_game_logic(self):
        self.game.user_input("abcdefg")
        self.game.find_longest_word()
        self.assertIsNotNone(self.game.longest_word)

if __name__ == "__main__":
    unittest.main()