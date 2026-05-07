import random

print("🎮 Welcome to Hangman Game!")

# Predefined word list
words = ["python", "java", "apple", "tiger", "robot"]

# Randomly choose a word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Count incorrect guesses
incorrect_guesses = 0

# Maximum allowed wrong guesses
max_attempts = 6

# Create blank display
display = ["_"] * len(word)


# Game Loop

while incorrect_guesses < max_attempts and "_" in display:

    print("\nWord:", " ".join(display))

    print("Incorrect guesses left:",
          max_attempts - incorrect_guesses)

    print("Guessed letters:",
          " ".join(guessed_letters))

    # Take input
    guess = input("\nEnter a letter: ").lower()

    # Check repeated guess
    if guess in guessed_letters:

        print("You already guessed that letter.")

        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Correct guess
    if guess in word:

        print("Correct guess!")

        for i in range(len(word)):

            if word[i] == guess:

                display[i] = guess

    # Wrong guess
    else:

        print("Wrong guess!")

        incorrect_guesses += 1


# Final Result

print("\nFinal Word:", word)

if "_" not in display:

    print("🎉 Congratulations! You won!")

else:

    print("😢 You lost! Better luck next time.")