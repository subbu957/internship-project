# Number Pattern Generator

## Project Introduction

This is a menu-driven Python program created for **Level 1 - Task 2** of the Cognifyz Technologies Software Development Internship. It allows users to generate five classic number patterns for a chosen number of rows using nested loops and functions.

## Objective

- Practice writing nested `for` loops to control rows, spaces, and number sequences.
- Organize each pattern cleanly into its own reusable Python function.
- Build a menu-driven command-line interface with proper input validation and an exit option.

## Features

- Supports five number patterns:
  1. **Right Triangle**
  2. **Inverted Right Triangle**
  3. **Number Pyramid**
  4. **Repeated Number Pattern**
  5. **Floyd's Triangle**
- Prompts the user to choose a pattern and enter the number of rows.
- Validates menu selections (`1`–`6`) and ensures the row count is a positive whole number.
- Allows generating multiple patterns in one session without restarting the program.
- Includes a clean **Exit** option (`6`).

## Python Concepts Used

- **Variables & Data Types:** integers and strings
- **Loops:** `while` loops for the program menu and validation, and nested `for` loops with `range()` for printing patterns
- **Conditional Statements:** `if`, `elif`, and `else` for handling menu choices and input checks
- **Functions:** separate functions for each pattern, menu display, and input validation
- **Exception Handling:** `try` / `except ValueError` to catch non-integer row inputs
- **Formatted Output:** `print(..., end=" ")` and `print()` to control spacing and line breaks

## How to Execute the Program

1. Ensure Python 3 is installed (`python --version`).
2. Open a terminal and navigate to the task directory:

   ```bash
   cd Level_1/Task_2_Number_Patterns
   ```

3. Run the script:

   ```bash
   python number_patterns.py
   ```

## Sample Output

```text
Welcome to the Number Pattern Generator!

--- Number Pattern Menu ---
1. Right Triangle
2. Inverted Right Triangle
3. Number Pyramid
4. Repeated Number Pattern
5. Floyd's Triangle
6. Exit
Enter your choice (1-6): 3
Enter the number of rows: 4

Number Pyramid:
      1 
    1 2 1 
  1 2 3 2 1 
1 2 3 4 3 2 1 

--- Number Pattern Menu ---
1. Right Triangle
2. Inverted Right Triangle
3. Number Pyramid
4. Repeated Number Pattern
5. Floyd's Triangle
6. Exit
Enter your choice (1-6): 5
Enter the number of rows: 4

Floyd's Triangle:
1 
2 3 
4 5 6 
7 8 9 10 

--- Number Pattern Menu ---
1. Right Triangle
2. Inverted Right Triangle
3. Number Pyramid
4. Repeated Number Pattern
5. Floyd's Triangle
6. Exit
Enter your choice (1-6): 6

Exiting the program. Goodbye!
```
