# Temperature Converter

## Project Introduction

This is a simple command-line Temperature Converter built in Python for **Level 2 - Task 4** of the Cognifyz Technologies Software Development Internship. It lets users convert temperatures between Celsius and Fahrenheit through a straightforward menu interface.

## Project Objective

- Practice writing modular Python functions for mathematical conversions.
- Use `while` loops and `if-elif-else` statements to build a repeatable menu-driven program.
- Validate numeric inputs safely using `try-except` blocks.

## Conversion Formulas

- **Celsius to Fahrenheit:**
  `F = (C * 9 / 5) + 32`
- **Fahrenheit to Celsius:**
  `C = (F - 32) * 5 / 9`

## Features

- Converts Celsius to Fahrenheit and Fahrenheit to Celsius.
- Accepts both integer and decimal temperature inputs (including negative values).
- Formats converted results neatly to **two decimal places**.
- Allows performing multiple conversions in one session without restarting.
- Handles invalid menu choices and non-numeric temperature inputs gracefully.
- Provides a clean **Exit** option (`3`).

## Technologies Used

- **Python 3** (standard built-in functions only; no external libraries)

## How It Works

```mermaid
flowchart TD
    Start["Start main()"] --> Menu["display_menu(): show options 1-3"]
    Menu --> Choice{"User choice"}
    Choice -- "1: C to F" --> GetC["get_valid_temperature(): parse float via try-except"]
    GetC -- "ValueError" --> GetC
    GetC -- "Valid float" --> CalcF["celsius_to_fahrenheit(): (C * 9 / 5) + 32"] --> PrintF["Print result with 2 decimals"] --> Menu
    Choice -- "2: F to C" --> GetF["get_valid_temperature(): parse float via try-except"]
    GetF -- "ValueError" --> GetF
    GetF -- "Valid float" --> CalcC["fahrenheit_to_celsius(): (F - 32) * 5 / 9"] --> PrintC["Print result with 2 decimals"] --> Menu
    Choice -- "3: Exit" --> Exit["Print Goodbye and exit"]
    Choice -- "Other" --> Err["Print invalid choice"] --> Menu
```

## How to Run the Program

1. Make sure Python 3 is installed (`python --version`).
2. Open a terminal and navigate to the task directory:

   ```bash
   cd Level_2/Task_4_Temperature_Converter
   ```

3. Run the script:

   ```bash
   python temperature_converter.py
   ```

## Sample Output

```text
Welcome to the Temperature Converter!

--- Temperature Converter Menu ---
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Enter your choice (1-3): 1
Enter temperature in Celsius: 100
100.00 Celsius = 212.00 Fahrenheit

--- Temperature Converter Menu ---
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Enter your choice (1-3): 2
Enter temperature in Fahrenheit: 98.6
98.60 Fahrenheit = 37.00 Celsius

--- Temperature Converter Menu ---
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Enter your choice (1-3): 3

Exiting Temperature Converter. Goodbye!
```
