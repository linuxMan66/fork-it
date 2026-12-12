import unittest

from guessing_game import GuessingGame


class GuessingGameTests(unittest.TestCase):
    def test_correct_guess(self):
        game = GuessingGame(secret=42)
        self.assertEqual(game.guess(42), "correct")
        self.assertEqual(game.attempts, 1)

    def test_too_low(self):
        game = GuessingGame(secret=42)
        self.assertEqual(game.guess(10), "too low")

    def test_too_high(self):
        game = GuessingGame(secret=42)
        self.assertEqual(game.guess(80), "too high")


if __name__ == "__main__":
    unittest.main()
