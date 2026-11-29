# Task 2: Number Patterns

**Cognifyz Technologies Software Development Internship**<br>
*Level 1 – Beginner*

---

## 📌 Project Overview & Objective

The **Number Patterns** generator is an interactive console application built with Python. It accepts a user-defined height and generates two geometric number patterns:
1. A **Right-Angled Number Triangle**
2. A **Centered Number Pyramid**

The core objective of this project is to develop and demonstrate mastery over multi-dimensional loops, dynamic loop bounds, terminal spacing geometry, modular function design, and defensive input validation.

---

## ✨ Features

- **Right-Angled Number Triangle:** Generates numbers starting from `1` up to the current row count across each progressive row.
- **Centered Number Pyramid:** Utilizes dynamic leading whitespace calculation to align the apex and tiers into a visually centered pyramid structure for single-digit heights (1–9). For heights 10–20, rows with two-digit numbers naturally expand in width.
- **User-Defined Height:** Allows the user to specify any pattern height from `1` to `20` rows.
- **Defensive Input Validation:**
  - Traps non-integer entries (strings, symbols, floating-point decimals) using `try ... except ValueError`.
  - Rejects zero, negative integers, and values exceeding `20` using boundary checks.
  - Keeps prompting the user until a valid integer within the acceptable range is entered.
- **Modular Code Architecture:** Separates console input and validation (`main()`) from pattern computation and rendering (`generate_patterns()`).

---

## 🛠️ Technologies Used & Python Requirements

- **Language:** Python 3.8+ (tested and verified on Python 3.13 / 3.14)
- **Standard Library Modules:** Built-in Python runtime (no third-party packages or external dependencies required)
- **Version Control:** Git & GitHub

---

## 🚀 Installation & Setup

1. Clone or download the repository:
   ```bash
   git clone https://github.com/chakriburidi237-crypto/Cognifyz-Software-Development.git
   ```
2. Navigate into the repository root:
   ```bash
   cd Cognifyz-Software-Development
   ```
3. No external virtual environment packages or `pip install` commands are needed since the project uses only the Python standard library.

---

## 💻 How to Execute the Program

### From the Repository Root
```bash
python Level-1-Beginner/Task-2-Number-Patterns/main.py
```

### From Inside the Task 2 Directory
```bash
cd Level-1-Beginner/Task-2-Number-Patterns
python main.py
```
*(On Windows systems with Python Launcher installed, you can also run `py main.py`)*

---

## 📋 Sample Input & Output

### Example 1: Pattern Height = 4
```text
=== Welcome to the Number Pattern Generator ===
Enter pattern height (1 to 20): 4

Right-Angled Number Triangle:
1
1 2
1 2 3
1 2 3 4

Centered Number Pyramid:
   1
  1 2
 1 2 3
1 2 3 4
```

### Example 2: Pattern Height = 7 (as shown in Terminal Evidence)
```text
=== Welcome to the Number Pattern Generator ===
Enter pattern height (1 to 20): 7

Right-Angled Number Triangle:
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
1 2 3 4 5 6
1 2 3 4 5 6 7

Centered Number Pyramid:
      1
     1 2
    1 2 3
   1 2 3 4
  1 2 3 4 5
 1 2 3 4 5 6
1 2 3 4 5 6 7
```

---

## 📸 Output Screenshot

![Task 2 Number Patterns Output](task-2-number-patterns.png)

---

## 🧠 Concepts Learned

| Python Concept | Application in Task 2 |
| :--- | :--- |
| **`for` Loops** | Controls sequential vertical row generation from row 1 up to the total requested height. |
| **Nested Loops** | Executes an inner loop inside each outer row iteration to print horizontal column sequences. |
| **`range()` Function** | Dynamically defines iteration bounds. Employs `range(1, rows + 1)` for rows and `range(1, row + 1)` for columns to comply with Python's stop-exclusive rule. |
| **Functions & Parameters** | Encapsulates pattern rendering inside `generate_patterns(rows)`, allowing any positive integer parameter to control execution. |
| **String Multiplication (`*`)** | Uses Python's string repetition operator (`" " * (rows - row)`) to generate single leading spaces for pyramid indentation. |
| **`try / except ValueError`** | Prevents runtime crashes when non-integer text (`"abc"`, `"3.5"`) is supplied to `int()`. |
| **Defensive Input Validation** | Combines an infinite `while True` loop with `continue` and boundary checks (`height < 1 or height > 20`) to enforce domain constraints. |
| **`if __name__ == "__main__":`** | Establishes the standard entry-point guard so the script runs cleanly standalone and remains safely importable. |

---

## 🧪 Test Cases & Actual Verification Results

All eight test scenarios were verified by executing `main.py` directly across valid, invalid, and boundary test inputs during milestone validation. *(Note: No permanent automated test files are stored in the repository; verification was performed directly on the application script).*

Below are the recorded, verified results:

| Test ID | Scenario Description | Input Value(s) | Expected Behavior | Actual Behavior / Output | Status |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **TC-01** | Standard valid size | `4` | Generates 4-row triangle and 4-row pyramid. | Both patterns generated with 4 rows. | **Passed** |
| **TC-02** | Non-numeric string | `abc` $\rightarrow$ `4` | Displays friendly error; re-prompts; accepts `4`. | `"Invalid input! Please enter a valid whole number."` printed; re-prompted; accepted `4`. | **Passed** |
| **TC-03** | Decimal / Float string | `3.5` $\rightarrow$ `4` | Trapped by `ValueError`; re-prompts; accepts `4`. | `"Invalid input! Please enter a valid whole number."` printed; re-prompted; accepted `4`. | **Passed** |
| **TC-04** | Zero boundary value | `0` $\rightarrow$ `4` | Rejects zero as out-of-range; re-prompts. | `"Out of range! Pattern height must be between 1 and 20."` printed; re-prompted; accepted `4`. | **Passed** |
| **TC-05** | Negative integer value | `-3` $\rightarrow$ `4` | Rejects negative value; re-prompts. | `"Out of range! Pattern height must be between 1 and 20."` printed; re-prompted; accepted `4`. | **Passed** |
| **TC-06** | Upper out-of-bounds | `21` $\rightarrow$ `4` | Rejects value $> 20$; re-prompts. | `"Out of range! Pattern height must be between 1 and 20."` printed; re-prompted; accepted `4`. | **Passed** |
| **TC-07** | Minimum boundary value | `1` | Accepts `1`; prints 1 row for triangle and pyramid. | Accepted `1`; printed single number `1` for both patterns. | **Passed** |
| **TC-08** | Maximum boundary value | `20` | Accepts `20`; prints 20 rows for triangle and pyramid. | Accepted `20`; printed 20 rows (rows 10–20 expand width due to two-digit numbers). | **Passed** |

---

## 🧗 Challenges Faced & Lessons Learned

1. **Python's Stop-Exclusive `range()` Rule:**
   - *Challenge:* Writing `range(1, row)` omitted the row number itself, causing Row 1 to be completely blank.
   - *Lesson:* To include value $k$ in Python, the upper bound must always be specified as $k + 1$ (`range(1, row + 1)`).
2. **Pyramid Column Width vs. Spacing Geometry:**
   - *Challenge:* When each number is followed by a space (`print(number, end=" ")`), using two leading spaces per row level shifts the pyramid too far to the right.
   - *Lesson:* Using one single leading space per row level (`" " * (rows - row)`) places each number above the space between numbers in the row beneath it, creating visual centering for single-digit heights (1–9). For heights 10–20, two-digit numbers naturally expand the row width.
3. **Defensive Validation Loop:**
   - *Challenge:* Preventing the program from terminating when an invalid string or float was entered.
   - *Lesson:* Combining `while True` with `try ... except ValueError` and `continue` allowed the application to recover gracefully and prompt the user again without recursive overhead.

---

## 🔮 Possible Future Improvements

- **Dynamic Padding for Multi-Digit Numbers:** Format numbers with dynamic column widths (e.g., `f"{number:2d} "`) so that pyramids with heights 10–20 remain centered despite two-digit numbers.
- **Inverted Patterns:** Implement options to print inverted right-angled triangles and inverted pyramids.
- **Continuous Session / Replay:** Add a replay prompt asking the user if they wish to draw another pattern without restarting the script.
- **Custom Fill Characters / Symbols:** Allow users to choose between numbers, asterisks (`*`), or custom symbols.
- **Pattern Selector Menu:** Provide an interactive menu allowing the user to select specific patterns individually rather than printing both sequentially.

---

## 👨‍💻 Author

- **Intern Name:** Surya Chakradhar
- **Internship Organization:** Cognifyz Technologies
- **Track:** Software Development (Python)
