# Cognifyz Software Development Internship
# Level 2 - Task 4: Temperature Converter
# Milestone 4: Final Testing, Documentation and Defensive Validation

import math
from converter import celsius_to_fahrenheit, fahrenheit_to_celsius

# Physical lower limits (Absolute Zero)
ABSOLUTE_ZERO_CELSIUS = -273.15
ABSOLUTE_ZERO_FAHRENHEIT = -459.67


def main():
    """
    Main interactive entry point for the Temperature Converter.
    Presents a menu loop allowing users to perform multiple conversions
    with defensive input validation against invalid inputs, sub-absolute-zero values,
    and special floating-point values (NaN, Infinity).
    """
    print("=== Welcome to the Temperature Converter ===")

    while True:
        # Display the menu options
        print("\n--- Temperature Converter Menu ---")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            raw_temp = input("Enter temperature in Celsius: ").strip()
            try:
                celsius = float(raw_temp)
                if not math.isfinite(celsius):
                    print("Error: Special values (NaN, Infinity) are not valid temperatures.")
                elif celsius < ABSOLUTE_ZERO_CELSIUS:
                    print(f"Error: Temperature cannot be below absolute zero ({ABSOLUTE_ZERO_CELSIUS}°C).")
                else:
                    fahrenheit = celsius_to_fahrenheit(celsius)
                    print(f"Result: {celsius}°C = {fahrenheit:.2f}°F")
            except ValueError:
                print(f"Error: '{raw_temp}' is not a valid number. Please enter a valid temperature.")

        elif choice == "2":
            raw_temp = input("Enter temperature in Fahrenheit: ").strip()
            try:
                fahrenheit = float(raw_temp)
                if not math.isfinite(fahrenheit):
                    print("Error: Special values (NaN, Infinity) are not valid temperatures.")
                elif fahrenheit < ABSOLUTE_ZERO_FAHRENHEIT:
                    print(f"Error: Temperature cannot be below absolute zero ({ABSOLUTE_ZERO_FAHRENHEIT}°F).")
                else:
                    celsius = fahrenheit_to_celsius(fahrenheit)
                    print(f"Result: {fahrenheit}°F = {celsius:.2f}°C")
            except ValueError:
                print(f"Error: '{raw_temp}' is not a valid number. Please enter a valid temperature.")

        elif choice == "3":
            # Exit option
            print("Thank you for using the Temperature Converter. Goodbye!")
            break

        else:
            # Handle invalid menu selections
            print("Invalid choice! Please select an option between 1 and 3.")


if __name__ == "__main__":
    main()
