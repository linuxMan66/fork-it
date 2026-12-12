#!/usr/bin/env python3
"""A simple command-line number guessing game."""

import random


class GuessingGame:
    def __init__(self, low=1, high=100, secret=None):
        self.low = low
        self.high = high
        self.secret = secret if secret is not None else random.randint(low, high)
        self.attempts = 0

    def guess(self, value):
        """Return 'correct', 'too low', or 'too high' for a guess."""
        self.attempts += 1
        if value == self.secret:
            return "correct"
        if value < self.secret:
            return "too low"
        return "too high"


def play():
    game = GuessingGame()
    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between {game.low} and {game.high}.\n")

    while True:
        try:
            value = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return

        result = game.guess(value)
        if result == "too low":
            print("Too low! Try again.")
        elif result == "too high":
            print("Too high! Try again.")
        else:
            print(f"Correct! You guessed it in {game.attempts} attempts.")
            return


if __name__ == "__main__":
    play()
