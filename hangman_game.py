import random

WORDS = [
    "python",
    "algorithm",
    "function",
    "variable",
    "keyboard",
    "terminal",
    "package",
    "dictionary",
    "iteration",
    "boolean",
]

STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """,
]


def play_hangman() -> None:
    secret_word = random.choice(WORDS)
    guessed_letters: set[str] = set()
    wrong_guesses = 0
    max_wrong = len(STAGES) - 1

    print("Welcome to Hangman!")

    while wrong_guesses < max_wrong:
        print(STAGES[wrong_guesses])
        display = " ".join(
            letter if letter in guessed_letters else "_" for letter in secret_word
        )
        print(f"Word: {display}")
        print(f"Wrong guesses left: {max_wrong - wrong_guesses}")
        if guessed_letters:
            print("Guessed letters:", ", ".join(sorted(guessed_letters)))

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
            if all(letter in guessed_letters for letter in secret_word):
                print(f"\nYou win! The word was '{secret_word}'.")
                return
        else:
            wrong_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.")

    print(STAGES[max_wrong])
    print(f"\nGame over! The word was '{secret_word}'.")


if __name__ == "__main__":
    while True:
        play_hangman()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break