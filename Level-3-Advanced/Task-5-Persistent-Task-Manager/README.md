# Task 5: Persistent Task Manager

**Cognifyz Technologies Software Development Internship**<br>
*Level 3 – Advanced*

---

## 📌 Project Description

The **Persistent Task Manager** extends the Level 2 Task Manager (Task 3) with **plain-text file persistence**. Instead of losing all tasks when the program exits, every created, completed, or deleted task is automatically saved to a UTF-8 text file (`tasks.txt`) and reloaded automatically on the next startup.

Built using only the Python standard library (with **no JSON, databases, or external packages**), the application demonstrates safe file I/O, custom field escaping, resilient error handling, and protection against accidental data loss.

---

## 🎯 Objectives

- Extend Task 3's modular architecture (`task.py` and `main.py`) with permanent file-based storage.
- Serialize and deserialize `Task` objects cleanly using a human-readable plain-text format.
- Load saved tasks automatically on application startup and calculate the next unique task ID.
- Persist every add, completion update, and deletion immediately to disk.
- Protect existing saved data against unreadable files, permission errors, and malformed lines.
- Maintain clean, beginner-friendly Python code without modifying Task 3.

---

## ✨ Features

- **Automatic Startup Loading:** Loads all saved tasks from `tasks.txt` when the program starts and resumes task ID numbering from `max(existing_id) + 1`.
- **Immediate Persistence on CRUD Operations:**
  - **Add Task:** Creates a `Task` object, saves to `tasks.txt`, and only increments `next_task_id` if saving succeeds.
  - **View Tasks:** Displays all active tasks (`[ID] Title - Description (Status)` or `[ID] Title (Status)` when no description is given).
  - **Mark Task as Completed:** Updates `completed = True` (never toggles completed tasks back to pending) and writes the change to disk.
  - **Delete Task:** Removes the matching task by ID and updates `tasks.txt` immediately.
- **Plain-Text Pipe-Delimited Storage (`tasks.txt`):**
  - Safely preserves commas, spaces, quotes, backslashes (`\`), pipe characters (`|`), and line breaks using `escape_field()` and `split_escaped_line()`.
- **Script-Relative Storage Path:** Anchors `tasks.txt` to the Task 5 script directory (`BASE_DIR`) so persistence works identically whether launched from the repository root or from inside the Task 5 folder.
- **Defensive Input Validation:**
  - Rejects empty or whitespace-only titles using `.strip()`.
  - Traps invalid menu options (`1–5`) and non-integer or non-positive task IDs (`try ... except ValueError`, `task_id <= 0`).

---

## 🛠️ Technologies Used

- **Language:** Python 3.8+ (tested on Python 3.13 / 3.14)
- **Standard Library:** `os` module and built-in UTF-8 file handling (`open`) — zero external dependencies
- **Version Control:** Git & GitHub

---

## 📁 Project Folder Structure

```text
Level-3-Advanced/Task-5-Persistent-Task-Manager/
├── main.py                          # Persistence logic, CRUD operations, validation, and menu loop
├── task.py                          # Task class definition with optional completed parameter
├── task-5-persistent-task-manager.png # Genuine terminal & storage evidence screenshot
└── README.md                        # Task 5 documentation
```

*(Note: `tasks.txt` is generated automatically at runtime in this folder when you add your first task and is intentionally not committed to the repository.)*

---

## 🚀 Installation & Execution Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/chakriburidi237-crypto/Cognifyz-Software-Development.git
cd Cognifyz-Software-Development
```

### 2. Run the Application

**From the repository root:**
```bash
python Level-3-Advanced/Task-5-Persistent-Task-Manager/main.py
```

**From inside the Task 5 folder:**
```bash
cd Level-3-Advanced/Task-5-Persistent-Task-Manager
python main.py
```

**Run the standalone `Task` class demonstration:**
```bash
python Level-3-Advanced/Task-5-Persistent-Task-Manager/task.py
```

---

## 💾 Data Persistence Design (`tasks.txt`)

Each task is stored on a single line in UTF-8 plain text using `|` (pipe) as the field separator:

```text
task_id|completed|title|description
```

### Why Pipe-Delimited + Escaping?
- **Commas & Spaces:** Unlike comma-separated files (`.csv`), commas and spaces in normal descriptions (e.g., `"Buy milk, eggs, and bread"`) require no special handling and stay completely readable.
- **Special Character Safety:**
  - `escape_field(text)` escapes backslashes (`\` → `\\`), pipes (`|` → `\|`), and line breaks before writing to disk.
  - `split_escaped_line(line)` scans each character during loading so it splits only on unescaped `|` delimiters and restores original backslashes and pipes accurately.

### Example `tasks.txt` Content
```text
2|True|Academy|
```

With descriptions and special characters:
```text
1|False|Buy groceries, snacks & water|Check C:\\Market\\List \| Bring bags, coins
2|True|Academy|Completed course notes
```

---

## 🛡️ Error Handling & Data Protection

Task 5 includes layered error protection so neither bad user input nor file failures can crash the application or silently erase saved data:

1. **Missing `tasks.txt` (First Launch):**
   - Displays `"No saved tasks file found. Starting with an empty task list."` and returns `([], True)` so the user can begin adding tasks normally. `tasks.txt` is created on the first successful save.
2. **Empty `tasks.txt`:**
   - Blank or whitespace-only lines are skipped cleanly, returning an empty list and starting `next_task_id` at `1`.
3. **Malformed Individual Lines:**
   - Lines with wrong field counts, invalid/non-positive IDs, duplicate IDs, unrecognized status strings (`True`/`False`), or empty titles are skipped with a warning message while **preserving all valid records** in the file.
4. **Unreadable Files (`PermissionError`, `UnicodeDecodeError`, `OSError`):**
   - `load_tasks()` returns `([], False)` and warns that existing file data will be preserved.
   - Menu options `1–4` and CRUD functions (`allow_save=loaded_ok`) block modifications so a stale empty list can **never** overwrite the unreadable `tasks.txt`.
   - If the file becomes readable again during the same session, `main()` reloads both `tasks` and `loaded_ok` cleanly and resumes normal operation.
5. **Unwritable Files & Save Rollback:**
   - `save_tasks()` catches `PermissionError` and `OSError` and returns `False`.
   - `add_task`, `mark_task_completed`, and `delete_task` roll back their in-memory changes if saving fails and never report a false success.

---

## 🖥️ Sample Application Output

```text
=== Welcome to the Persistent Task Manager ===
No saved tasks file found. Starting with an empty task list.

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 1
Enter task title: Application startup
Enter task description (optional):
Task 'Application startup' added and saved successfully (ID: 1).

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 1
Enter task title: Academy
Enter task description (optional):
Task 'Academy' added and saved successfully (ID: 2).

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 2

--- Current Tasks ---
[1] Application startup (Pending)
[2] Academy (Pending)
---------------------

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 3
Enter task ID to mark as completed: 2
Task 'Academy' (ID: 2) marked as completed and saved.

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 4
Enter task ID to delete: 1
Task 'Application startup' (ID: 1) deleted and saved successfully.

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 2

--- Current Tasks ---
[2] Academy (Completed)
---------------------

--- Menu ---
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
Enter your choice (1-5): 5
Exiting Persistent Task Manager. Goodbye!
```

---

## 📷 Screenshot Evidence

Genuine terminal execution and persisted `tasks.txt` file output:

![Task 5 Persistent Task Manager Output](task-5-persistent-task-manager.png)

---

## 🧪 Testing Details & Verified Results

The application was verified against a full regression and error-protection test suite:

| # | Test Scenario | Verified Behavior | Status |
|:---:|:---|:---|:---:|
| 1 | **Missing Storage File** | First launch reports no saved file (`loaded_ok=True`), creates `tasks.txt` on first add. | **PASS** |
| 2 | **Empty Storage File** | Blank/whitespace-only `tasks.txt` loads safely as `[]` with `next_task_id = 1`. | **PASS** |
| 3 | **Add, View, Complete, Delete** | All CRUD operations update both memory and `tasks.txt` immediately. | **PASS** |
| 4 | **Restart Persistence & ID Continuation** | After restarting `main.py`, completed/remaining tasks reload accurately and `next_task_id` continues at `max + 1`. | **PASS** |
| 5 | **Special Characters Round-Trip** | Titles and descriptions containing commas, `|`, `\`, and spaces save and reload unchanged. | **PASS** |
| 6 | **Malformed Records Mixed with Valid Data** | Invalid lines are skipped with warnings while valid records stay intact. | **PASS** |
| 7 | **Unreadable File (`UnicodeDecodeError` / `PermissionError`)** | Loading returns `([], False)`, options `1–4` are blocked, and original file bytes remain untouched. | **PASS** |
| 8 | **Same-Session Readability Restoration** | Restoring readability mid-session reloads both `tasks` and `loaded_ok` cleanly without overwriting existing data. | **PASS** |
| 9 | **Unwritable File Rollback** | Simulated read-only save failure reverts in-memory mutations and reports failure accurately. | **PASS** |
| 10 | **Input Validation** | Rejects empty/whitespace titles (no ID consumed), invalid menu choices (`abc`, `3.5`, `0`, `6`), and invalid/non-positive/missing task IDs. | **PASS** |
