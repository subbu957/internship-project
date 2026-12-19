# Number Guessing Game

## Project Introduction

This is a simple terminal-based Number Guessing Game built in Python as part of **Level 1 - Task 1** of the Cognifyz Technologies Software Development Internship. The computer picks a random secret number between 1 and 100, and the player tries to guess it within 7 chances using simple high/low hints.

## Objective

- Practice fundamental Python programming concepts such as variables, conditional statements (`if`, `elif`, `else`), loops (`while`), functions, and basic exception handling.
- Build a clean, interactive command-line game that validates user input and handles game replay smoothly.

## Technologies Used

- **Python 3** (tested on Python 3.13)
- **`random` module** (Python standard library)

## Features

- Generates a random whole number between `1` and `100` for every round.
- Limits the player to a maximum of **7 attempts** per game.
- Gives clear `"Too low!"` and `"Too high!"` hints after each incorrect guess.
- Shows how many chances remain after each wrong guess.
- Validates user input (handles non-numeric text, decimals, blank inputs, and numbers outside `1-100`) without wasting an attempt.
- Displays a congratulatory message with the number of attempts used when guessed correctly.
- Reveals the correct number if all 7 attempts are used.
- Asks the player whether they want to play another round (`y`/`n`).

## How It Works

```mermaid
flowchart TD
    Start["Start main()"] --> Init["Pick secret_number (1 to 100) and set max_attempts = 7"]
    Init --> CheckAttempts{"More attempts remaining?"}
    CheckAttempts -- "No" --> GameOver["Display Game Over and reveal secret_number"]
    CheckAttempts -- "Yes" --> GetGuess["get_valid_guess(): validate whole number (1 to 100)"]
    GetGuess -- "Invalid or out of range" --> GetGuess
    GetGuess -- "Valid guess" --> Compare{"Compare guess vs secret_number"}
    Compare -- "Lower" --> TooLow["Print Too low! and remaining chances"]
    Compare -- "Higher" --> TooHigh["Print Too high! and remaining chances"]
    Compare -- "Equal" --> Win["Print Congratulations and attempts used"]
    TooLow --> CheckAttempts
    TooHigh --> CheckAttempts
    Win --> PlayAgain["ask_play_again() (y or n)"]
    GameOver --> PlayAgain
    PlayAgain -- "y or yes" --> Init
    PlayAgain -- "n or no" --> End["Print Goodbye and exit"]
```

## How to Run the Program

1. Make sure Python 3 is installed on your computer (`python --version`).
2. Open a terminal or command prompt and navigate to this task folder:

   ```bash
   cd Level_1/Task_1_Text_Based_Game
   ```

3. Run the game script:

   ```bash
   python game.py
   ```

## Sample Output

```text
Welcome to the Number Guessing Game!

--- New Game ---
I have picked a number between 1 and 100.
You have 7 chances to guess it.

Attempt 1/7 - Enter your guess (1-100): abc
Invalid input. Please enter a whole number.

Attempt 1/7 - Enter your guess (1-100): 150
Out of range. Please enter a number between 1 and 100.

Attempt 1/7 - Enter your guess (1-100): 50
Too low! Try a higher number.
Chances remaining: 6

Attempt 2/7 - Enter your guess (1-100): 75
Too high! Try a lower number.
Chances remaining: 5

Attempt 3/7 - Enter your guess (1-100): 62
Too high! Try a lower number.
Chances remaining: 4

Attempt 4/7 - Enter your guess (1-100): 56
Too high! Try a lower number.
Chances remaining: 3

Attempt 5/7 - Enter your guess (1-100): 53

Congratulations! You guessed the correct number (53).
Attempts used: 5 out of 7

Do you want to play again? (y/n): n

Thank you for playing. Goodbye!
```
