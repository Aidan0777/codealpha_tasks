import random

words = ["python", "hangman", "random", "coding", "simple"]

word_to_guess = random.choice(words)

guessed_word = ["_"] * len(word_to_guess)

max_incorrect_guesses = 6
incorrect_guesses = 0

guessed_letters = []

print("Welcome to Hangman!")
print("You have 6 chances to guess the word.")
print(" ".join(guessed_word))

while incorrect_guesses < max_incorrect_guesses and "_" in guessed_word:
    guess = input("Guess a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter. Try again.")
        continue

    guessed_letters.append(guess)

    if guess in word_to_guess:
        print(f"Good guess! '{guess}' is in the word.")
        for index, letter in enumerate(word_to_guess):
            if letter == guess:
                guessed_word[index] = guess
    else:
        incorrect_guesses += 1
        print(f"Wrong guess! You have {max_incorrect_guesses - incorrect_guesses} chances left.")

    print(" ".join(guessed_word))

if "_" not in guessed_word:
    print("Congratulations! You guessed the word:", word_to_guess)
else:
    print(" Out of chances! The word was:", word_to_guess)
