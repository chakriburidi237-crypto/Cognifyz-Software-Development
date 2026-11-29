# Cognifyz Software Development Internship
# Level 1 - Task 2: Number Patterns
# Milestone 6: Defensive Input Validation & Boundary Guarding

def generate_patterns(rows):
    """
    Generates and prints two number patterns based on the given height (rows):
    1. A right-angled number triangle
    2. A centered number pyramid
    """
    # 1. Generate Right-Angled Number Triangle
    print("Right-Angled Number Triangle:")
    for row in range(1, rows + 1):
        for number in range(1, row + 1):
            print(number, end=" ")
        print()

    # Print a blank line to neatly separate the two patterns
    print()

    # 2. Generate Centered Number Pyramid
    print("Centered Number Pyramid:")
    for row in range(1, rows + 1):
        # Indent each line with leading spaces (one space per missing row) to center the numbers
        print(" " * (rows - row), end="")
        for number in range(1, row + 1):
            print(number, end=" ")
        print()

def main():
    """
    Prompts the user repeatedly until a valid integer between 1 and 20 is provided,
    then calls generate_patterns to display both patterns.
    """
    print("=== Welcome to the Number Pattern Generator ===")

    while True:
        user_input = input("Enter pattern height (1 to 20): ")

        # 1. Type Validation: Check if the input is a valid whole integer
        try:
            height = int(user_input)
        except ValueError:
            print("Invalid input! Please enter a valid whole number.\n")
            continue  # Re-prompt user

        # 2. Range Validation: Ensure the height is strictly between 1 and 20
        if height < 1 or height > 20:
            print("Out of range! Pattern height must be between 1 and 20.\n")
            continue  # Re-prompt user

        # Input is valid; exit the input loop
        break

    print()
    # Call the pattern generator function with the validated height
    generate_patterns(height)

# Standard Python execution guard
if __name__ == "__main__":
    main()
