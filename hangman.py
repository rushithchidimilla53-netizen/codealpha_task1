import random
WORDS = ["python", "hangman", "developer", "internship", "programming"]

MAX_INCORRECT_GUESSES = 6

HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]
def choose_word():
    """Randomly select a word from the predefined word list."""
    return random.choice(WORDS)
def display_progress(word, guessed_letters):
    """Show the word with guessed letters revealed and others as underscores."""
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display.strip()
def play_hangman():
    word = choose_word()
    guessed_letters = []
    incorrect_guesses = 0
    print("=" * 40)
    print(" WELCOME TO HANGMAN")
    print("=" * 40)
    print(f"The word has {len(word)} letters. You have {MAX_INCORRECT_GUESSES} incorrect guesses allowed.\n")
    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        print(HANGMAN_STAGES[incorrect_guesses])
        print("Word: " + display_progress(word, guessed_letters))
        print(f"Guessed letters: {', '.join(guessed_letters) if guessed_letters else 'None'}")
        print(f"Incorrect guesses remaining: {MAX_INCORRECT_GUESSES - incorrect_guesses}")
        guess = input("\nGuess a letter: ").lower().strip()
        # Basic input validation
        if len(guess) != 1 or not guess.isalpha():
            print("\n Please enter a single letter.\n")
            continue
        if guess in guessed_letters:
            print(f"\n You already guessed '{guess}'. Try a different letter.\n")
            continue
        guessed_letters.append(guess)
        if guess in word:
            print(f"\n Good guess! '{guess}' is in the word.\n")
            # Check for win
            if all(letter in guessed_letters for letter in word):
                print(HANGMAN_STAGES[incorrect_guesses])
                print(f"Word: {display_progress(word, guessed_letters)}")
                print(f"\n🎉 Congratulations! You guessed the word: '{word}'")
                return
        else:
            incorrect_guesses += 1
            print(f"\n Sorry, '{guess}' is not in the word.\n")

    # Player lost
    print(HANGMAN_STAGES[incorrect_guesses])
    print(f"\n💀 Game over! You've run out of guesses.")
    print(f"The word was: '{word}'")
def main():
    while True:
        play_hangman()
        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != "y":
            print("\nThanks for playing Hangman! Goodbye. 👋")
            break
if __name__ == "__main__":
    main()
