def celsius_to_fahrenheit(celsius):
    """Convert temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def get_valid_temperature(prompt):
    """Prompt the user until a valid integer or decimal number is entered."""
    while True:
        user_input = input(prompt).strip()
        try:
            return float(user_input)
        except ValueError:
            print("Invalid input. Please enter a numeric temperature value.")


def display_menu():
    """Display the temperature conversion menu."""
    print("\n--- Temperature Converter Menu ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")


def main():
    print("Welcome to the Temperature Converter!")

    while True:
        display_menu()
        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            celsius = get_valid_temperature("Enter temperature in Celsius: ")
            fahrenheit = celsius_to_fahrenheit(celsius)
            print(f"{celsius:.2f} Celsius = {fahrenheit:.2f} Fahrenheit")
        elif choice == "2":
            fahrenheit = get_valid_temperature("Enter temperature in Fahrenheit: ")
            celsius = fahrenheit_to_celsius(fahrenheit)
            print(f"{fahrenheit:.2f} Fahrenheit = {celsius:.2f} Celsius")
        elif choice == "3":
            print("\nExiting Temperature Converter. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
