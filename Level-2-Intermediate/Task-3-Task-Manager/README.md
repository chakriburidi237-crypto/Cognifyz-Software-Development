# Task 3: Task Manager

**Cognifyz Technologies Software Development Internship**<br>
*Level 2 – Intermediate*

---

## 📌 Project Overview & Objective

The **Task Manager** is a modular, interactive console application built with Python. It allows users to create, view, complete, and delete tasks in an in-memory task tracking system through a clear, numbered command-line interface.

The core objective of this project is to apply Object-Oriented Programming (OOP) fundamentals, manage in-memory collections of objects, implement full CRUD (Create, Read, Update, Delete) capabilities, enforce defensive input validation, and establish clean modular architecture by separating data modeling (`task.py`) from user interaction and application logic (`main.py`).

---

## 📁 Project Folder Structure

```
Level-2-Intermediate/Task-3-Task-Manager/
├── main.py                    # Application entry point, CRUD functions, and menu loop
├── task.py                    # Task class definition and data model
├── task-3-task-manager.png    # Genuine terminal execution screenshot
└── README.md                  # Comprehensive task documentation
```

---

## ✨ Features

- **Object-Oriented Data Modeling (`Task` class):**
  - Encapsulates each task's `task_id`, `title`, `description`, and `completed` status into a dedicated object.
  - Implements `__str__()` to provide clean, human-readable string representation of tasks.
- **In-Memory Storage & Auto-Incrementing IDs:**
  - Manages task objects dynamically in a standard Python list.
  - Automatic sequential ID assignment ensures each task receives a unique ID.
  - Deleted task IDs are never reused, preserving data integrity.
- **Full CRUD Functionality:**
  - **Create (Add Task):** Creates new task objects and appends them to the in-memory list.
  - **Read (View Tasks):** Lists all active tasks with their ID, title, description, and status (`Pending` or `Completed`). Displays a friendly notice if the list is empty.
  - **Update (Mark Task as Completed):** Finds a task by ID and sets its status to `Completed`. Informs the user if the task is already completed and prevents toggling back.
  - **Delete (Delete Task):** Locates a task by ID and removes it cleanly from the in-memory list.
- **Interactive Menu-Driven Interface:**
  - Continuous `while True` loop presenting options 1 through 5.
  - Graceful exit with option 5.
- **Defensive Input Validation:**
  - Rejects empty and whitespace-only task titles using `.strip()`.
  - Rejects task title input without consuming or incrementing the task ID counter.
  - Handles non-numeric (`abc`), floating-point decimal (`3.5`), and out-of-bounds (`0`, `6`, `99`) menu selections without crashing.
  - Traps non-numeric (`xyz`), zero (`0`), and negative (`-5`) task IDs using `try ... except ValueError` and boundary checks.
  - Displays user-friendly error messages when a requested task ID does not exist.

---

## 🛠️ Technologies Used & Python Requirements

- **Language:** Python 3.8+ (tested and verified on Python 3.13 / Python 3.14)
- **Standard Library Modules:** Pure Python standard library (no third-party dependencies required)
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
3. No virtual environment packages or `pip install` commands are needed since the project uses only the Python standard library.

---

## 💻 How to Execute the Application

### From the Repository Root
```bash
python Level-2-Intermediate/Task-3-Task-Manager/main.py
```

### From Inside the Task 3 Directory
```bash
cd Level-2-Intermediate/Task-3-Task-Manager
python main.py
```

### Running the Standalone Task Model Demonstration
```bash
python Level-2-Intermediate/Task-3-Task-Manager/task.py
```

---

## 📋 Menu Options & Usage Guide

When launched, the program displays an interactive menu:

```text
=== Welcome to the Task Manager ===

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5):
```

| Option | Action | Required Input | Description |
|:---:|:---|:---|:---|
| **1** | **Add Task** | Title (required), Description (optional) | Prompts for a non-empty title and optional description, assigns the next sequential ID, and adds the task. |
| **2** | **View Tasks** | None | Displays all tasks currently in memory. Shows `No tasks found` if the list is empty. |
| **3** | **Mark Task as Completed** | Task ID (positive integer) | Finds the task by ID and sets its status to `Completed`. |
| **4** | **Delete Task** | Task ID (positive integer) | Removes the matching task object from the in-memory list. |
| **5** | **Exit** | None | Displays a farewell message and exits the program cleanly. |

---

## 🖥️ Example Terminal Session

```text
=== Welcome to the Task Manager ===

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 1
Enter task title: Finish Task 5
Enter task description (optional): Code Test
Task 'Finish Task 5' added successfully (ID: 1).

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 1
Enter task title: Read document
Enter task description (optional): Dscription
Task 'Read document' added successfully (ID: 2).

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 2

--- Current Tasks ---
[1] Finish Task 5 - Code Test (Pending)
[2] Read document - Dscription (Pending)
---------------------

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 3
Enter task ID to mark as completed: 1
Task 'Finish Task 5' (ID: 1) marked as completed.

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 4
Enter task ID to delete: 2
Task 'Read document' (ID: 2) deleted successfully.

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 2

--- Current Tasks ---
[1] Finish Task 5 - Code Test (Completed)
---------------------

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 5
Exiting Task Manager. Goodbye!
```

---

## 📷 Screenshot Evidence

Below is the verified screenshot of the running console application captured directly from the terminal:

![Task 3 Task Manager Output](task-3-task-manager.png)

---

## 🧠 Concepts Learned & Applied

### 1. Object-Oriented Programming (OOP)
- **Classes and Instances:** Defined a custom `Task` class to model real-world task entities with dedicated attributes (`task_id`, `title`, `description`, `completed`).
- **Constructor Method (`__init__`):** Initialized task attributes upon instantiation, setting default completion status to `False`.
- **String Representation (`__str__`):** Overrode the special dunder method `__str__` to enable direct printing of `Task` objects (`print(task)`) in a readable format.

### 2. In-Memory Collection Management
- **List of Objects:** Used a standard Python list `tasks = []` to store references to `Task` instances.
- **Linear Search:** Iterated through objects using `for task in tasks:` to locate matching tasks by their `task.task_id` attribute.
- **List Deletion:** Used `tasks.remove(task)` to delete task objects by object reference.

### 3. Defensive Programming & Error Handling
- **Whitespace Sanitation (`strip()`):** Stripped leading and trailing whitespace from string inputs to reliably detect and reject empty titles (`if not title:`).
- **Exception Handling (`try ... except ValueError`):** Safely parsed string inputs into integers for task IDs and handled non-numeric strings without crashing the program.
- **Range & Boundary Verification:** Rejected zero and negative task IDs (`task_id <= 0`) and out-of-range menu options.

### 4. Modular Code Architecture
- Separated data modeling (`task.py`) from user interface and application logic (`main.py`).
- Used the `if __name__ == "__main__":` guard to allow modules to be both imported and run standalone for testing.

---

## 🧪 Test Scenarios & Actual Verified Results

All 14 test scenarios were formally executed and verified against `main.py`:

| # | Test Scenario | Input Tested | Expected Outcome | Actual Result | Status |
|:---:|:---|:---|:---|:---|:---:|
| 1 | **Empty Task List** | Menu choice `2` | Friendly empty list message | `No tasks found. Your task list is empty.` | **PASS** |
| 2 | **Add Valid Tasks** | Title & description provided | Tasks created with sequential IDs | Tasks added with IDs 1 and 2 | **PASS** |
| 3 | **Reject Empty Title** | Menu `1`, Enter key (`""`) | Rejection, no ID increment | `Error: Task title cannot be empty. Task not added.` | **PASS** |
| 4 | **Reject Whitespace Title** | Menu `1`, Spaces (`"   "`) | Rejection, no ID increment | `Error: Task title cannot be empty. Task not added.` | **PASS** |
| 5 | **View All Tasks** | Menu choice `2` | Display all active tasks | All created tasks listed with `[ID] Title (Pending)` | **PASS** |
| 6 | **Mark Task Completed** | Menu `3`, Task ID `1` | Status changes to Completed | `Task 'Setup Git Repository' (ID: 1) marked as completed.` | **PASS** |
| 7 | **Re-Marking Completed Task** | Menu `3`, Task ID `1` | Inform user, do not toggle | `Task ID 1 is already marked as completed.` | **PASS** |
| 8 | **Non-Existent Task ID (Complete)** | Menu `3`, Task ID `99` | Friendly not found message | `Task ID 99 not found. Please check the ID and try again.` | **PASS** |
| 9 | **Non-Numeric ID (Complete)** | Menu `3`, Input `'abc'` | Trapped by `ValueError` | `Error: 'abc' is not a valid task ID. Please enter a valid integer.` | **PASS** |
| 10 | **Delete Existing Task** | Menu `4`, Task ID `2` | Task removed from list | `Task 'Write Documentation' (ID: 2) deleted successfully.` | **PASS** |
| 11 | **Non-Existent Task ID (Delete)** | Menu `4`, Task ID `99` | Friendly not found message | `Task ID 99 not found. Nothing was deleted.` | **PASS** |
| 12 | **Non-Numeric ID (Delete)** | Menu `4`, Input `'xyz'` | Trapped by `ValueError` | `Error: 'xyz' is not a valid task ID. Please enter a valid integer.` | **PASS** |
| 13 | **Invalid Menu Choices** | Choices `'abc'`, `'3.5'`, `'0'`, `'6'` | Friendly invalid choice message | `Invalid choice. Please enter a number between 1 and 5.` | **PASS** |
| 14 | **Clean Application Exit** | Menu choice `5` | Farewell message, loop breaks | `Exiting Task Manager. Goodbye!` | **PASS** |

---

## ⚠️ Current Scope & Limitations

> [!IMPORTANT]
> **In-Memory Storage Scope:**
> In this intermediate task (Task 3), tasks are stored exclusively in **RAM (in-memory list)** during runtime. All created tasks and modifications exist only while the application process is running and will disappear when the application exits.
>
> **Persistent Storage (JSON / File Persistence)** is intentionally reserved for **Level 3 – Task 5: Persistent Task Manager**, where file reading, writing, and serialization will be fully implemented.
