import random
import string
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

# -----------------------------
# Load words from file
# -----------------------------

def load_words(difficulty):

    filename = ""

    if difficulty == 8:
        filename = "easy.txt"

    elif difficulty == 6:
        filename = "medium.txt"

    elif difficulty == 4:
        filename = "hard.txt"

    try:
        with open(filename, "r") as file:
            words = file.read().splitlines()
            return words

    except FileNotFoundError:
        print(Fore.RED + f"{filename} file not found!")
        return []


# -----------------------------
# Word categories and hints
# -----------------------------

word_hints = {

    # Easy
    "sun": ("Nature", "Center of our solar system"),
    "cat": ("Animal", "Common pet animal"),
    "dog": ("Animal", "Man's best friend"),
    "apple": ("Fruit", "Keeps the doctor away"),
    "pen": ("object", "used to write something"),

    # Medium
    "python": ("Programming", "Popular programming language"),
    "robot": ("Technology", "Machine that performs tasks"),
    "garden": ("Nature", "Place with plants and flowers"),
    "planet": ("Space", "Earth is one"),

    # Hard
    "algorithm": ("Computer Science", "Step-by-step problem solving method"),
    "database": ("Technology", "Stores organized data"),
    "cybersecurity": ("Technology", "Protection from hackers"),
    "microprocessor": ("Computer Hardware", "Brain of computer")
}

# -----------------------------
# Choose difficulty level
# -----------------------------

def choose_difficulty():

    print(Fore.CYAN + "\nChoose Difficulty Level")
    print("1. Easy (8 chances)")
    print("2. Medium (6 chances)")
    print("3. Hard (4 chances)")

    while True:

        choice = input("Enter choice (1/2/3): ")

        if choice == "1":
            return 8

        elif choice == "2":
            return 6

        elif choice == "3":
            return 4

        else:
            print(Fore.RED + "Invalid choice!")


# -----------------------------
# Display game status
# -----------------------------

def display_game(display, guessed_letters,
                 incorrect_guesses,
                 max_attempts,
                 score):

    print(Fore.YELLOW + "Word: " + " ".join(display))

    print(Fore.CYAN +
          f"Incorrect guesses left: {max_attempts - incorrect_guesses}")

    print(Fore.MAGENTA +
          "Guessed letters: " + " ".join(sorted(guessed_letters)))

    # Remaining letters
    alphabet = set(string.ascii_lowercase)
    remaining = alphabet - guessed_letters

    print(Fore.BLUE +
          "Remaining letters: " + " ".join(sorted(remaining)))

    print(Fore.GREEN + f"Score: {score}")


# -----------------------------
# Main game function
# -----------------------------

def play_game():

    max_attempts = choose_difficulty()

    words = load_words(max_attempts)

    if not words:
        return False

    # Choose random word
    word = random.choice(words).lower()

    guessed_letters = set()

    incorrect_guesses = 0

    score = 0

    display = ["_"] * len(word)

    # Get category and hint
    category, hint = word_hints.get(
        word,
        ("General", "No hint available")
    )

    print(Fore.CYAN + f"\nCategory: {category}")
    print(Fore.CYAN + f"Hint: {hint}")

    # -----------------------------
    # Game loop
    # -----------------------------

    while incorrect_guesses < max_attempts and "_" in display:

        display_game(
            display,
            guessed_letters,
            incorrect_guesses,
            max_attempts,
            score
        )

        guess = input(
            Fore.WHITE + "\nEnter a letter: "
        ).lower()

        # Empty input validation
        if guess == "":
            print(Fore.RED + "Input cannot be empty!")
            continue

        # Single alphabet validation
        if not guess.isalpha() or len(guess) != 1:
            print(Fore.RED +
                  "Please enter only one valid letter!")
            continue

        # Already guessed validation
        if guess in guessed_letters:
            print(Fore.RED +
                  "You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        # Correct guess
        if guess in word:

            print(Fore.GREEN + "Correct Guess!")

            score += 10

            for i in range(len(word)):

                if word[i] == guess:
                    display[i] = guess

        # Wrong guess
        else:

            print(Fore.RED + "Wrong Guess!")

            incorrect_guesses += 1

            score -= 5

    # -----------------------------
    # Final Result
    # -----------------------------

    print(Fore.YELLOW + "\nFinal Word:", word)

    if "_" not in display:

        print(Fore.GREEN +
              "🎉 Congratulations! You Won!")

        return True

    else:
        print(Fore.RED +
              "😢 You Lost! Better Luck Next Time.")

        return False

# -----------------------------
# Main Program
# -----------------------------

def main():

    wins = 0
    losses = 0

    print(Fore.CYAN +
          "🎮 Welcome to Advanced Hangman Game 🎮")

    while True:

        result = play_game()

        if result:
            wins += 1

        else:
            losses += 1

        # Statistics
        print(Fore.YELLOW +
              "\n===== GAME STATISTICS =====")

        print(Fore.GREEN + f"Wins: {wins}")

        print(Fore.RED + f"Losses: {losses}")

        # Play again option
        play_again = input(
            Fore.CYAN +
            "\nDo you want to play again? (yes/no): "
        ).lower()

        if play_again != "yes":

            print(Fore.MAGENTA +
                  "Thanks for playing!")

            break


# -----------------------------
# Run Program
# -----------------------------

main()