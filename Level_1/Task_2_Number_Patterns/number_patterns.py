def print_right_triangle(rows):
    """Print Pattern 1: Right Triangle."""
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def print_inverted_right_triangle(rows):
    """Print Pattern 2: Inverted Right Triangle."""
    # Start from 'rows' and step down to 1
    for i in range(rows, 0, -1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def print_number_pyramid(rows):
    """Print Pattern 3: Number Pyramid."""
    for i in range(1, rows + 1):
        # Print leading spaces to center each row
        for space in range(rows - i):
            print("  ", end="")

        # Print ascending numbers from 1 to i
        for j in range(1, i + 1):
            print(j, end=" ")

        # Print descending numbers from i - 1 down to 1
        for j in range(i - 1, 0, -1):
            print(j, end=" ")

        print()


def print_repeated_number_pattern(rows):
    """Print Pattern 4: Repeated Number Pattern."""
    for i in range(1, rows + 1):
        # Repeat the current row number i times
        for j in range(i):
            print(i, end=" ")
        print()


def print_floyds_triangle(rows):
    """Print Pattern 5: Floyd's Triangle."""
    current_number = 1
    for i in range(1, rows + 1):
        for j in range(i):
            print(current_number, end=" ")
            current_number += 1
        print()


def get_valid_rows():
    """Ask the user for a positive integer number of rows."""
    while True:
        user_input = input("Enter the number of rows: ").strip()

        try:
            rows = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a positive whole number.")
            continue

        if rows <= 0:
            print("Number of rows must be greater than 0.")
            continue

        return rows


def display_menu():
    """Display the pattern selection menu."""
    print("\n--- Number Pattern Menu ---")
    print("1. Right Triangle")
    print("2. Inverted Right Triangle")
    print("3. Number Pyramid")
    print("4. Repeated Number Pattern")
    print("5. Floyd's Triangle")
    print("6. Exit")


def main():
    print("Welcome to the Number Pattern Generator!")

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("\nExiting the program. Goodbye!")
            break

        if choice not in ("1", "2", "3", "4", "5"):
            print("Invalid choice. Please enter a number between 1 and 6.")
            continue

        rows = get_valid_rows()
        print()

        if choice == "1":
            print("Right Triangle:")
            print_right_triangle(rows)
        elif choice == "2":
            print("Inverted Right Triangle:")
            print_inverted_right_triangle(rows)
        elif choice == "3":
            print("Number Pyramid:")
            print_number_pyramid(rows)
        elif choice == "4":
            print("Repeated Number Pattern:")
            print_repeated_number_pattern(rows)
        elif choice == "5":
            print("Floyd's Triangle:")
            print_floyds_triangle(rows)


if __name__ == "__main__":
    main()
