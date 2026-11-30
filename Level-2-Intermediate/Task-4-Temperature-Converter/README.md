# Task 4: Temperature Converter

**Cognifyz Technologies Software Development Internship**<br>
*Level 2 – Intermediate*

---

## 📌 Project Overview & Objective

The **Temperature Converter** is a modular, interactive command-line application developed in Python. It provides bidirectional temperature conversion between the Celsius and Fahrenheit temperature scales with rigorous physical boundary enforcement and defensive input validation.

The primary objective of this project is to apply modular programming principles by separating computational mathematics (`converter.py`) from user interaction and validation (`main.py`), implement robust error handling using `try ... except ValueError`, handle edge cases with `math.isfinite()`, and validate thermodynamic boundary constraints (Absolute Zero).

---

## 📁 Project Folder Structure

```
Level-2-Intermediate/Task-4-Temperature-Converter/
├── converter.py                     # Temperature conversion functions and standalone tests
├── main.py                          # Interactive menu, defensive validation, and CLI loop
├── task-4-temperature-converter.png # Genuine terminal execution screenshot
└── README.md                        # Comprehensive task documentation
```

---

## 📐 Mathematical Conversion Formulas

The application implements the standard scientific conversion formulas between the Celsius and Fahrenheit scales:

1. **Celsius to Fahrenheit:**
   $$\text{Fahrenheit} = \left(\text{Celsius} \times \frac{9}{5}\right) + 32$$

2. **Fahrenheit to Celsius:**
   $$\text{Celsius} = (\text{Fahrenheit} - 32) \times \frac{5}{9}$$

---

## ✨ Features

- **Bidirectional Conversion:**
  - Converts Celsius to Fahrenheit.
  - Converts Fahrenheit to Celsius.
- **Modular Code Architecture:**
  - `converter.py` encapsulates pure calculation logic with zero user interface dependencies.
  - `main.py` manages the interactive command loop, user input prompts, formatted output, and validation.
- **Defensive Input Validation:**
  - Traps non-numeric text (`abc`, `hello`, symbols, and empty inputs) using `try ... except ValueError`.
  - Rejects special non-finite floating-point values (`nan`, `inf`, `-inf`) using Python's built-in `math.isfinite()`.
  - Rejects invalid menu choices (`abc`, `1.5`, `0`, `4`) without crashing and redisplays the menu.
- **Thermodynamic Boundary Enforcement (Absolute Zero):**
  - Rejects temperatures below physical absolute zero:
    - Celsius: Minimum valid value is **$-273.15^\circ\text{C}$**.
    - Fahrenheit: Minimum valid value is **$-459.67^\circ\text{F}$**.
  - Correctly accepts the exact absolute zero boundary values.
- **Formatted Two-Decimal Output:**
  - Displays conversion results with two decimal places of precision (`{fahrenheit:.2f}°F`, `{celsius:.2f}°C`).
- **Interactive Multi-Conversion Session:**
  - Managed via a continuous `while True` loop allowing multiple conversions in a single session.
  - Graceful exit through menu option `3`.

---

## 🛠️ Technologies Used & Python Requirements

- **Language:** Python 3.8+ (tested and verified on Python 3.13 / Python 3.14)
- **Standard Library Modules:** `math` (built-in; no third-party packages or external dependencies required)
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

## 💻 How to Execute the Application

### From the Repository Root
```bash
python Level-2-Intermediate/Task-4-Temperature-Converter/main.py
```

### From Inside the Task 4 Directory
```bash
cd Level-2-Intermediate/Task-4-Temperature-Converter
python main.py
```

### Running the Standalone Conversion Module Tests
```bash
python Level-2-Intermediate/Task-4-Temperature-Converter/converter.py
```

---

## 📋 Menu Options & Usage Guide

When launched, the program displays the interactive menu:

```text
=== Welcome to the Temperature Converter ===

--- Temperature Converter Menu ---
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Enter your choice (1-3):
```

| Option | Operation | Input Required | Output Format |
|:---:|:---|:---|:---|
| **1** | **Celsius to Fahrenheit** | Numerical temperature $\ge -273.15$ | `Result: <C>°C = <F>°F` |
| **2** | **Fahrenheit to Celsius** | Numerical temperature $\ge -459.67$ | `Result: <F>°F = <C>°C` |
| **3** | **Exit** | None | Displays farewell message and terminates cleanly. |

---

## 🖥️ Example Terminal Session

```text
=== Welcome to the Temperature Converter ===

--- Temperature Converter Menu ---
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Enter your choice (1-3): 1
Enter temperature in Celsius: 37
Result: 37.0°C = 98.60°F

--- Temperature Converter Menu ---
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Enter your choice (1-3): 2
Enter temperature in Fahrenheit: 110
Result: 110.0°F = 43.33°C

--- Temperature Converter Menu ---
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Enter your choice (1-3): 3
Thank you for using the Temperature Converter. Goodbye!
```

---

## 📷 Screenshot Evidence

Below is the verified screenshot of the running application captured directly from the terminal:

![Task 4 Temperature Converter Output](task-4-temperature-converter.png)

---

## 🧠 Concepts Learned & Applied

### 1. Modular Architecture & Separation of Concerns
- **Logic Isolation:** Implemented pure mathematical logic inside `converter.py` and dedicated user interaction/validation inside `main.py`.
- **Reusable Import:** Cleanly imported functions using `from converter import celsius_to_fahrenheit, fahrenheit_to_celsius`.

### 2. Robust Exception Handling (`try ... except ValueError`)
- Handled potential runtime conversion crashes when converting raw strings to floats (`float(raw_temp)`).
- Intercepted `ValueError` safely to display user-friendly error messages without crashing the application loop.

### 3. Floating-Point Sanitization (`math.isfinite()`)
- In standard Python, strings such as `'nan'`, `'inf'`, and `'-inf'` successfully parse into float objects without raising `ValueError`.
- Used `math.isfinite()` to ensure only finite, real numerical temperatures are processed, preventing invalid calculations.

### 4. Domain & Boundary Validation
- Implemented real-world physical boundaries using constants:
  - `ABSOLUTE_ZERO_CELSIUS = -273.15`
  - `ABSOLUTE_ZERO_FAHRENHEIT = -459.67`
- Enforced lower-bound limits with informative error messages while correctly accepting the boundary values themselves.

---

## 🧪 Test Scenarios & Actual Verified Results

All 16 test scenarios were executed against `main.py` and strictly verified:

| # | Test Scenario | Input Tested | Expected Outcome | Actual Result | Status |
|:---:|:---|:---|:---|:---|:---:|
| 1 | **Freezing Point (°C → °F)** | Choice `1`, Temp `0` | `32.00°F` | `Result: 0.0°C = 32.00°F` | **PASS** |
| 2 | **Room Temp (°C → °F)** | Choice `1`, Temp `25` | `77.00°F` | `Result: 25.0°C = 77.00°F` | **PASS** |
| 3 | **Decimal Input (°C → °F)** | Choice `1`, Temp `25.5` | `77.90°F` | `Result: 25.5°C = 77.90°F` | **PASS** |
| 4 | **Freezing Point (°F → °C)** | Choice `2`, Temp `32` | `0.00°C` | `Result: 32.0°F = 0.00°C` | **PASS** |
| 5 | **Room Temp (°F → °C)** | Choice `2`, Temp `77` | `25.00°C` | `Result: 77.0°F = 25.00°C` | **PASS** |
| 6 | **Body Temp (°F → °C)** | Choice `2`, Temp `98.6` | `37.00°C` | `Result: 98.6°F = 37.00°C` | **PASS** |
| 7 | **Non-Numeric Input (°C)** | Choice `1`, Temp `'abc'` | Friendly error, reprompt | `Error: 'abc' is not a valid number.` | **PASS** |
| 8 | **Non-Numeric Input (°F)** | Choice `2`, Temp `'hello'` | Friendly error, reprompt | `Error: 'hello' is not a valid number.` | **PASS** |
| 9 | **Empty Input** | Choice `1`, Enter (`""`) | Friendly error, reprompt | `Error: '' is not a valid number.` | **PASS** |
| 10 | **Invalid Menu Choices** | Choices `'abc'`, `'1.5'`, `'0'`, `'4'` | Friendly invalid choice message | `Invalid choice! Please select an option between 1 and 3.` | **PASS** |
| 11 | **Below Absolute Zero (°C)** | Choice `1`, Temp `-274` | Reject with limit message | `Error: Temperature cannot be below absolute zero (-273.15°C).` | **PASS** |
| 12 | **Below Absolute Zero (°F)** | Choice `2`, Temp `-460` | Reject with limit message | `Error: Temperature cannot be below absolute zero (-459.67°F).` | **PASS** |
| 13 | **Absolute Zero Boundary** | `-273.15°C` and `-459.67°F` | Accepted and converted | `-273.15°C = -459.67°F` / `-459.67°F = -273.15°C` | **PASS** |
| 14 | **Special Values (`nan`, `inf`, `-inf`)** | `'nan'`, `'inf'`, `'-inf'` | Trapped by `math.isfinite()` | `Error: Special values (NaN, Infinity) are not valid temperatures.` | **PASS** |
| 15 | **Multiple Conversions** | `37°C` then `110°F` | Continuous loop operation | Both conversions executed cleanly in one session | **PASS** |
| 16 | **Clean Application Exit** | Choice `3` | Goodbye message and break | `Thank you for using the Temperature Converter. Goodbye!` | **PASS** |

---

## ⚠️ Current Scope & Limitations

- **Scale Coverage:** Currently supports Celsius and Fahrenheit scales. Expansion to Kelvin or Rankine scales represents a natural future enhancement.
- **Interface:** Command-line console interface. A graphical user interface (Tkinter/PyQt) or web interface could be built on top of the modular `converter.py` logic.
- **Conversion History:** Calculations are displayed on screen during runtime without persistent logging.
