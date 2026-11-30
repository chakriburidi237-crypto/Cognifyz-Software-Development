# Cognifyz Software Development Internship
# Level 2 - Task 4: Temperature Converter
# Milestone 1: Basic Conversion Functions


def celsius_to_fahrenheit(celsius):
    """
    Converts a temperature from Celsius to Fahrenheit.
    Formula: (celsius * 9 / 5) + 32
    """
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit


def fahrenheit_to_celsius(fahrenheit):
    """
    Converts a temperature from Fahrenheit to Celsius.
    Formula: (fahrenheit - 32) * 5 / 9
    """
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius


# Standalone demonstration and testing
if __name__ == "__main__":
    print("=== Temperature Converter: Milestone 1 Demonstration ===\n")

    print("--- Celsius to Fahrenheit ---")
    c_samples = [0, 25, 100, 37.0]
    for c in c_samples:
        result_f = celsius_to_fahrenheit(c)
        print(f"{c}°C = {result_f}°F")

    print("\n--- Fahrenheit to Celsius ---")
    f_samples = [32, 77, 212, 98.6]
    for f in f_samples:
        result_c = fahrenheit_to_celsius(f)
        print(f"{f}°F = {result_c}°C")
