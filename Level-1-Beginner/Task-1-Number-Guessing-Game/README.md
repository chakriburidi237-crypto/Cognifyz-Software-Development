# Task 1: Number Guessing Game

**Cognifyz Technologies Software Development Internship**  
*Level 1 – Beginner*

---

## 📌 Project Overview & Objective

The **Number Guessing Game** is an interactive, console-based game written in Python. The computer secretly chooses a random whole number between 1 and 10, and the player is invited to guess it. With each attempt, the game guides the player with directional feedback until the correct number is found.

The primary objective of this project is to build a rock-solid, beginner-friendly foundation in Python development, covering fundamental control flow, user input handling, defensive programming, and session management.

---

## 🎮 Game Rules

1. The target number is an integer randomly selected within the inclusive range of **1 to 10**.
2. The player can take as many guesses as needed until the correct number is found.
3. Guesses must be valid whole numbers between **1 and 10**:
   - Non-numeric inputs (letters, special characters, decimals) are rejected with a helpful error.
   - Out-of-bounds numbers (less than 1 or greater than 10) are rejected with a range notice.
   - **Invalid attempts do NOT count toward the total score.**
4. Directional hints (`Too HIGH!` or `Too LOW!`) are provided after every incorrect valid guess.
5. Upon guessing correctly, the game reveals the number, displays the total count of valid attempts taken, and offers to start a new round.

---

## ✨ Features

- **Pseudo-Random Number Generation:** Uses Python's standard `random.randint()` function to select an unpredictable target number between 1 and 10 on every game session.
- **Continuous Guessing Loop:** Employs a `while True` loop with controlled `break` execution to permit repeated attempts without premature termination.
- **Directional Hints (High/Low):** Guides the player using conditional branches (`if-elif-else`) to narrow down the target intelligently.
- **Robust Input Validation:**
  - Traps conversion errors with `try ... except ValueError` to prevent unexpected crashes when text or symbols are entered.
  - Implements boundary checks (`1 <= guess <= 10`) to safeguard valid domain bounds.
- **Isolated Valid Attempt Counter:** Increments strictly after both type and range checks succeed, ensuring players are not penalized for typos or invalid entries.
- **Replay Capability:** Features an outer session loop that resets the secret number and attempt counter whenever the player opts to play again.

---

## 💻 Python Requirements

- **Python Version:** Python 3.8 or higher (tested on Python 3.13)
- **External Dependencies:** None (uses standard library modules: `random`, `sys`)

---

## 🚀 How to Run the Program

1. Open your terminal or command prompt.
2. Navigate to this task directory:
   ```bash
   cd Level-1-Beginner/Task-1-Number-Guessing-Game
   ```
3. Run the script using the Python interpreter:
   ```bash
   python main.py
   ```
   *(On Windows with Python Launcher, you can also run: `py main.py`)*

---

## 🧠 Concepts Learned

| Concept | Application in Task 1 |
| :--- | :--- |
| **Modules & Standard Library** | Imported and utilized `random.randint()` for pseudo-random number generation. |
| **Console I/O & Type Casting** | Used `input()` to capture keyboard entries and `int()` to parse numeric strings into integers. |
| **Control Flow & Branching** | Implemented multi-way decision trees using `if`, `elif`, and `else` for game outcome evaluations. |
| **Loops & Loop Controls** | Utilized nested `while True` loops, combining `break` to exit loops and `continue` to restart iterations on invalid input. |
| **Exception Handling** | Employed `try` and `except ValueError` to catch non-integer entries gracefully and prevent runtime crashes. |
| **State Management** | Tracked and reset game states (`secret_number` and `valid_attempts`) across consecutive rounds. |
| **Execution Guards** | Added `if __name__ == "__main__":` to ensure proper modular structure and standalone execution. |

---

## 🧪 Verified Test Cases

The following test scenarios were executed against `main.py` using controlled automated test inputs:

| Test ID | Test Scenario | Input Sequence | Expected Result | Actual Result | Status |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Non-numeric string validation | `"abc"`, `8`, `"no"` | Rejects `"abc"` with `"Invalid input!"`; re-prompts; counter ignores invalid entry; completes on `8` with 1 valid attempt. | `"Invalid input! Please enter a valid whole number."` displayed; finished with 1 valid attempt. | **Passed** |
| **TC-02** | Float / decimal input validation | `"4.7"`, `8`, `"no"` | Rejects `"4.7"` with `"Invalid input!"`; re-prompts; counter ignores invalid entry; completes on `8` with 1 valid attempt. | `"Invalid input! Please enter a valid whole number."` displayed; finished with 1 valid attempt. | **Passed** |
| **TC-03** | Lower out-of-bounds boundary | `"0"`, `8`, `"no"` | Rejects `"0"` with `"Out of range!"`; re-prompts; counter ignores invalid entry; completes on `8` with 1 valid attempt. | `"Out of range! Please enter a number between 1 and 10."` displayed; finished with 1 valid attempt. | **Passed** |
| **TC-04** | Upper out-of-bounds boundary | `"11"`, `8`, `"no"` | Rejects `"11"` with `"Out of range!"`; re-prompts; counter ignores invalid entry; completes on `8` with 1 valid attempt. | `"Out of range! Please enter a number between 1 and 10."` displayed; finished with 1 valid attempt. | **Passed** |
| **TC-05** | Directional hints & boundary inputs | `"1"`, `"10"`, `8`, `"no"` *(secret=8)* | `"1"` outputs `"Too LOW!"`; `"10"` outputs `"Too HIGH!"`; `"8"` outputs `"Congratulations!"` with total 3 valid attempts. | Printed `"Too LOW!"`, `"Too HIGH!"`, `"Congratulations!"`, and `"Total valid guesses taken: 3"`. | **Passed** |
| **TC-06** | Replay option & counter reset | Round 1: `5`, `8`, `"yes"`<br>Round 2: `2`, `"no"` | Round 1 finishes in 2 attempts; confirms replay; Round 2 generates new secret (`2`), resets counter, finishes in 1 attempt, exits cleanly. | Round 1: 2 attempts; Round 2: 1 attempt with fresh secret; cleanly terminated on `"no"`. | **Passed** |

---

## 📋 Example Execution

```text
=== Welcome to the Number Guessing Game ===
I have chosen a secret number between 1 and 10.
Keep guessing until you find the right number!

Enter your guess (between 1 and 10): 15
Out of range! Please enter a number between 1 and 10.

Enter your guess (between 1 and 10): hello
Invalid input! Please enter a valid whole number.

Enter your guess (between 1 and 10): 4
Too LOW! Try again.

Enter your guess (between 1 and 10): 8
Too HIGH! Try again.

Enter your guess (between 1 and 10): 6
Congratulations! You guessed the correct number: 6!
Total valid guesses taken: 3

Do you want to play again? (yes/no): yes

Awesome! Starting a new round...
----------------------------------------

Enter your guess (between 1 and 10): 3
Congratulations! You guessed the correct number: 3!
Total valid guesses taken: 1

Do you want to play again? (yes/no): no

Thank you for playing the Number Guessing Game! Goodbye!
```

---

## 👨‍💻 Author

- **Intern Name:** Surya Chakradhar
- **Internship Organization:** Cognifyz Technologies
- **Track:** Software Development (Python)
