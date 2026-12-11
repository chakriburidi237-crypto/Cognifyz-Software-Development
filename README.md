# Cognifyz Software Development Internship

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Internship](https://img.shields.io/badge/Internship-Cognifyz_Technologies-blue)](#internship-information)
[![Progress](https://img.shields.io/badge/Progress-6%2F6_Completed-brightgreen)](#progress-tracking)

---

## 📌 Project Overview

This repository contains the complete portfolio of **all six tasks** implemented during the **Cognifyz Technologies Software Development Internship**. The projects progress across three structured difficulty levels—**Level 1 (Beginner)**, **Level 2 (Intermediate)**, and **Level 3 (Advanced)**—covering Python fundamentals, object-oriented design, defensive input validation, plain-text file persistence, interactive web scraping, and automated unit testing.

All six tasks have been implemented, verified, and documented with modular code, usage instructions, and execution evidence inside their respective task directories.

---

## 🏢 Internship Information

- **Company:** Cognifyz Technologies
- **Domain:** Software Development
- **Role:** Software Development Intern
- **Language / Ecosystem:** Python 3.8+
- **Repository Architecture:** Modular multi-level project structure

---

## 🗂️ Repository Structure

```text
Cognifyz-Software-Development/
├── Level-1-Beginner/
│   ├── Task-1-Number-Guessing-Game/
│   │   ├── main.py
│   │   ├── README.md
│   │   └── task-1-number-guessing-game.png
│   └── Task-2-Number-Patterns/
│       ├── main.py
│       ├── README.md
│       └── task-2-number-patterns.png
├── Level-2-Intermediate/
│   ├── Task-3-Task-Manager/
│   │   ├── main.py
│   │   ├── task.py
│   │   ├── README.md
│   │   └── task-3-task-manager.png
│   └── Task-4-Temperature-Converter/
│       ├── converter.py
│       ├── main.py
│       ├── README.md
│       └── task-4-temperature-converter.png
├── Level-3-Advanced/
│   ├── Task-5-Persistent-Task-Manager/
│   │   ├── main.py
│   │   ├── task.py
│   │   ├── README.md
│   │   └── task-5-persistent-task-manager.png
│   └── Task-6-Interactive-Web-Scraping/
│       ├── data/
│       │   └── books.csv
│       ├── screenshots/
│       │   └── task-6-interactive-web-scraping.png
│       ├── tests/
│       │   └── test_scraper.py
│       ├── main.py
│       ├── scraper.py
│       ├── requirements.txt
│       └── README.md
├── screenshots/
├── demo-video/
├── .gitignore
└── README.md
```

---

## 🎯 Task Categories & Implemented Solutions

### Level 1: Beginner
Focuses on core programming fundamentals, control flow, loops, and interactive terminal interfaces.
- **[Task 1 – Number Guessing Game](Level-1-Beginner/Task-1-Number-Guessing-Game/):** Random number generation, comparison branching, attempt tracking, input validation, and replay loop.
- **[Task 2 – Number Patterns](Level-1-Beginner/Task-2-Number-Patterns/):** Nested `for` loops, right-angled triangle and centered number pyramid generation, and height boundary validation (`1–20`).

### Level 2: Intermediate
Focuses on modular design, object-oriented programming, collection management, and defensive validation.
- **[Task 3 – Task Manager](Level-2-Intermediate/Task-3-Task-Manager/):** Object-oriented `Task` modeling (`task.py`), in-memory CRUD menu (`main.py`), auto-incrementing IDs, and exception handling.
- **[Task 4 – Temperature Converter](Level-2-Intermediate/Task-4-Temperature-Converter/):** Separated math module (`converter.py`), bidirectional Celsius/Fahrenheit conversion, `math.isfinite()` checks, and absolute-zero validation.

### Level 3: Advanced
Focuses on permanent storage, fault-tolerant file I/O, HTTP scraping, HTML parsing, Pandas analysis, and mocked unit testing.
- **[Task 5 – Persistent Task Manager](Level-3-Advanced/Task-5-Persistent-Task-Manager/):** Plain-text UTF-8 storage (`tasks.txt`), custom delimiter escaping (`|`, `\`), unreadable-file protection, and CRUD rollback handling.
- **[Task 6 – Interactive Web Scraper](Level-3-Advanced/Task-6-Interactive-Web-Scraping/):** Multi-page book scraper targeting `https://books.toscrape.com/` using Requests, BeautifulSoup4, Pandas tables/statistics, UTF-8 CSV export, and mocked `unittest` coverage.

---

## 📊 Progress Tracking

| Level | Task ID | Task Name | Status | Directory |
| :--- | :--- | :--- | :---: | :--- |
| **Level 1** | Task 1 | Number Guessing Game | ✅ Completed | [Level-1-Beginner/Task-1-Number-Guessing-Game/](Level-1-Beginner/Task-1-Number-Guessing-Game/) |
| **Level 1** | Task 2 | Number Patterns | ✅ Completed | [Level-1-Beginner/Task-2-Number-Patterns/](Level-1-Beginner/Task-2-Number-Patterns/) |
| **Level 2** | Task 3 | Task Manager | ✅ Completed | [Level-2-Intermediate/Task-3-Task-Manager/](Level-2-Intermediate/Task-3-Task-Manager/) |
| **Level 2** | Task 4 | Temperature Converter | ✅ Completed | [Level-2-Intermediate/Task-4-Temperature-Converter/](Level-2-Intermediate/Task-4-Temperature-Converter/) |
| **Level 3** | Task 5 | Persistent Task Manager | ✅ Completed | [Level-3-Advanced/Task-5-Persistent-Task-Manager/](Level-3-Advanced/Task-5-Persistent-Task-Manager/) |
| **Level 3** | Task 6 | Interactive Web Scraper | ✅ Completed | [Level-3-Advanced/Task-6-Interactive-Web-Scraping/](Level-3-Advanced/Task-6-Interactive-Web-Scraping/) |

*Legend: ⏳ Pending | 🔄 In Progress | ✅ Completed*

---

## 🛠️ Technologies & Tools

- **Core Language:** Python 3.8+
- **External Libraries (Task 6):** `requests`, `beautifulsoup4`, `pandas`
- **Testing & Quality:** Python `unittest` & `unittest.mock`
- **Version Control:** Git & GitHub
- **Environment Management:** Python Virtual Environments (`venv`)

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/chakriburidi237-crypto/Cognifyz-Software-Development.git
cd Cognifyz-Software-Development
```

### 2. Set Up a Virtual Environment (Recommended)

#### On Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### On Windows (Command Prompt / CMD)
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

#### On macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies (Required for Task 6)
Tasks 1 through 5 use only the Python standard library. To install dependencies for **Task 6 – Interactive Web Scraper**, run:

```bash
pip install -r Level-3-Advanced/Task-6-Interactive-Web-Scraping/requirements.txt
```

### 4. Run Any Internship Task

```bash
# Task 1 – Number Guessing Game
python Level-1-Beginner/Task-1-Number-Guessing-Game/main.py

# Task 2 – Number Patterns
python Level-1-Beginner/Task-2-Number-Patterns/main.py

# Task 3 – Task Manager
python Level-2-Intermediate/Task-3-Task-Manager/main.py

# Task 4 – Temperature Converter
python Level-2-Intermediate/Task-4-Temperature-Converter/main.py

# Task 5 – Persistent Task Manager
python Level-3-Advanced/Task-5-Persistent-Task-Manager/main.py

# Task 6 – Interactive Web Scraper
python Level-3-Advanced/Task-6-Interactive-Web-Scraping/main.py
```

### 5. Run Task 6 Unit Tests
```bash
python -m unittest discover -s Level-3-Advanced/Task-6-Interactive-Web-Scraping/tests -v
```

---

## 📸 Screenshots & Deliverables

Each completed task contains its own detailed `README.md` and execution screenshot inside its respective task directory:

- Task 1 Screenshot: [`Level-1-Beginner/Task-1-Number-Guessing-Game/task-1-number-guessing-game.png`](Level-1-Beginner/Task-1-Number-Guessing-Game/task-1-number-guessing-game.png)
- Task 2 Screenshot: [`Level-1-Beginner/Task-2-Number-Patterns/task-2-number-patterns.png`](Level-1-Beginner/Task-2-Number-Patterns/task-2-number-patterns.png)
- Task 3 Screenshot: [`Level-2-Intermediate/Task-3-Task-Manager/task-3-task-manager.png`](Level-2-Intermediate/Task-3-Task-Manager/task-3-task-manager.png)
- Task 4 Screenshot: [`Level-2-Intermediate/Task-4-Temperature-Converter/task-4-temperature-converter.png`](Level-2-Intermediate/Task-4-Temperature-Converter/task-4-temperature-converter.png)
- Task 5 Screenshot: [`Level-3-Advanced/Task-5-Persistent-Task-Manager/task-5-persistent-task-manager.png`](Level-3-Advanced/Task-5-Persistent-Task-Manager/task-5-persistent-task-manager.png)
- Task 6 Screenshot: [`Level-3-Advanced/Task-6-Interactive-Web-Scraping/screenshots/task-6-interactive-web-scraping.png`](Level-3-Advanced/Task-6-Interactive-Web-Scraping/screenshots/task-6-interactive-web-scraping.png)

*(Top-level [`screenshots/`](screenshots/) and [`demo-video/`](demo-video/) placeholder folders currently contain `.gitkeep` only.)*

---

## 👤 Author

- **Intern Name:** Surya Chakradhar
- **GitHub:** [@chakriburidi237-crypto](https://github.com/chakriburidi237-crypto)
- **Organization:** Cognifyz Technologies
