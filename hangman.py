import random

WORDS = ["PYTHON", "COMPUTER", "PROGRAM", "GITHUB", "COLLEGE"]

HANGMAN = [
    """
     +---+
     |   |
         |
         |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    ========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    ========
    """
]

def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0
    max_wrong = 6

    print("=== HANGMAN WORD GUESSING GAME ===")

    while wrong_guesses < max_wrong:
        display = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        print(HANGMAN[wrong_guesses])
        print("Word:", display)
        print("Wrong attempts left:", max_wrong - wrong_guesses)

        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You guessed the word:", secret_word)
            return

        guess = input("Enter one letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print(HANGMAN[wrong_guesses])
    print("Game over! The word was:", secret_word)

if __name__ == "__main__":
    play_game()
