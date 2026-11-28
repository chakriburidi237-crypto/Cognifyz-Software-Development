import random

# Cognifyz Software Development Internship
# Level 1 - Task 1: Number Guessing Game (Milestone 5: Attempt Counter & Replay Loop)

def main():
    print("=== Welcome to the Number Guessing Game ===")
    print("I have chosen a secret number between 1 and 10.")
    print("Keep guessing until you find the right number!\n")

    # Outer loop to support multiple game sessions (replay functionality)
    while True:
        # 1. Generate a new secret number and initialize the valid attempts counter for each round
        secret_number = random.randint(1, 10)
        valid_attempts = 0

        # Inner loop for guessing within the current round
        while True:
            user_input = input("Enter your guess (between 1 and 10): ")

            # 2. Type Validation: Ensure input is a valid whole number
            try:
                player_guess = int(user_input)
            except ValueError:
                print("Invalid input! Please enter a valid whole number.\n")
                continue  # Does not increment the counter; prompts again

            # 3. Range Validation: Ensure number is between 1 and 10
            if player_guess < 1 or player_guess > 10:
                print("Out of range! Please enter a number between 1 and 10.\n")
                continue  # Does not increment the counter; prompts again

            # 4. Increment the counter only after passing both validations
            valid_attempts += 1

            # 5. Game Logic: Compare guess with the secret number
            if player_guess == secret_number:
                print(f"Congratulations! You guessed the correct number: {secret_number}!")
                print(f"Total valid guesses taken: {valid_attempts}\n")
                break  # Exit the guessing loop when guessed correctly
            elif player_guess > secret_number:
                print("Too HIGH! Try again.\n")
            else:
                print("Too LOW! Try again.\n")

        # 6. Replay Option: Ask if the player wants to play another round
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again in ("yes", "y"):
            print("\nAwesome! Starting a new round...")
            print("-" * 40 + "\n")
        else:
            print("\nThank you for playing the Number Guessing Game! Goodbye!")
            break  # Exit the outer replay loop to end the program

if __name__ == "__main__":
    main()
