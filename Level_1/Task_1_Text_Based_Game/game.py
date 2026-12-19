import random


def get_valid_guess(attempt, max_attempts):
    """Prompt the player until a valid integer between 1 and 100 is entered."""
    while True:
        user_input = input(f"\nAttempt {attempt}/{max_attempts} - Enter your guess (1-100): ").strip()

        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Out of range. Please enter a number between 1 and 100.")
            continue

        return guess


def play_game():
    """Run one round of the number guessing game with a 7-attempt limit."""
    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts_used = 0

    print("\n--- New Game ---")
    print("I have picked a number between 1 and 100.")
    print(f"You have {max_attempts} chances to guess it.")

    while attempts_used < max_attempts:
        attempts_used += 1
        guess = get_valid_guess(attempts_used, max_attempts)

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"\nCongratulations! You guessed the correct number ({secret_number}).")
            print(f"Attempts used: {attempts_used} out of {max_attempts}")
            return

        remaining = max_attempts - attempts_used
        if remaining > 0:
            print(f"Chances remaining: {remaining}")

    # Executed only if the loop ends without a correct guess
    print(f"\nGame over! You have used all {max_attempts} chances.")
    print(f"The correct number was {secret_number}.")


def ask_play_again():
    """Ask the player if they want to start another round."""
    while True:
        choice = input("\nDo you want to play again? (y/n): ").strip().lower()

        if choice == "y" or choice == "yes":
            return True
        elif choice == "n" or choice == "no":
            return False
        else:
            print("Invalid choice. Please enter 'y' or 'n'.")


def main():
    print("Welcome to the Number Guessing Game!")

    keep_playing = True
    while keep_playing:
        play_game()
        keep_playing = ask_play_again()

    print("\nThank you for playing. Goodbye!")


if __name__ == "__main__":
    main()
