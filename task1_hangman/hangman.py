"""Hangman: guess the secret word before you run out of lives."""
import random
import string
from pathlib import Path

WORD_FILE = Path(__file__).parent / "words.txt"
MAX_MISTAKES = 6

# One picture for each number of mistakes, from 0 to 6.
GALLOWS = [
    r"""
  +---+
  |   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
=========""",
]


def load_words():
    """Return every word of 5 to 9 letters from the word file."""
    words = WORD_FILE.read_text(encoding="utf-8").split()
    return [word for word in words if 5 <= len(word) <= 9]


def masked(word, guessed):
    """apple with {p, e} -> _ p p _ e"""
    shown = []
    for letter in word:
        if letter in guessed:
            shown.append(letter)
        else:
            shown.append("_")
    return " ".join(shown)


def check_guess(text, guessed):
    """Return an error message, or an empty string if the guess is fine."""
    if len(text) != 1 or text not in string.ascii_lowercase:
        return "Please type one letter from a to z."
    if text in guessed:
        return f"You already tried '{text}'."
    return ""


def ask_letter(guessed):
    """Keep asking until the player types one new letter."""
    while True:
        text = input("Your guess: ").strip().lower()
        problem = check_guess(text, guessed)
        if not problem:
            return text
        print(problem)


def play(word):
    """Play one game. Return True if the player wins."""
    guessed = set()
    mistakes = 0

    while mistakes < MAX_MISTAKES:
        wrong = sorted(guessed - set(word))
        print(GALLOWS[mistakes])
        print(f"Word:  {masked(word, guessed)}")
        print(f"Wrong: {', '.join(wrong)}    Lives left: {MAX_MISTAKES - mistakes}")

        letter = ask_letter(guessed)
        guessed.add(letter)

        if letter in word:
            print("Correct!")
        else:
            mistakes += 1
            print("Not in the word.")

        if set(word) <= guessed:
            print(f'\nYou won! The word was "{word}".')
            return True

    print(GALLOWS[mistakes])
    print(f'\nYou lost. The word was "{word}".')
    return False


def main():
    try:
        words = load_words()
    except FileNotFoundError:
        print(f"Word file not found. Put words.txt in: {WORD_FILE.parent}")
        return
    if not words:
        print("The word file has no words of 5 to 9 letters.")
        return

    print("Welcome to Hangman!")
    while True:
        play(random.choice(words))
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()