import random

def hangman():
    words = ["apple", "house", "river", "music", "chair", "school"]
    secret_word = random.choice(words)
    guessed_letters = set()
    attempts = 6

    print("Welcome to Hangman")
    print("Try to guess the word one letter at a time")

    while attempts > 0:
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "_"

        print("\nWord:", " ".join(display_word))
        print("Guessed letters:", " ".join(sorted(guessed_letters)))
        print("Attempts left:", attempts)

        if "_" not in display_word:
            print("You guessed the word correctly:", secret_word)
            return

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter")
            continue

        guessed_letters.add(guess)

        if guess not in secret_word:
            attempts -= 1
            print("That letter is not in the word")

    print("Game over. The word was:", secret_word)


if __name__ == "__main__":
    hangman()