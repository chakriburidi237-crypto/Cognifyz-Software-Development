# Cognifyz Software Development Internship
# Level 3 - Task 5: Persistent Task Manager
# Milestone 2: Persistent Text-File Storage and Interactive Menu

import os
from task import Task

# Store tasks.txt in the same folder as main.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS_FILE = os.path.join(BASE_DIR, "tasks.txt")


# --------------- Text-File Serialization Helpers ---------------

def escape_field(text):
    """
    Escapes backslashes, pipe delimiters, and line breaks so special characters
    in titles or descriptions do not break the pipe-delimited text format.
    """
    value = str(text)
    value = value.replace("\\", "\\\\")
    value = value.replace("|", "\\|")
    value = value.replace("\r", "").replace("\n", "\\n")
    return value


def split_escaped_line(line):
    """
    Splits a pipe-delimited line into separate fields while respecting backslash escapes.
    Restores escaped backslashes (\\), pipes (\\|), and newlines (\\n).
    """
    fields = []
    current = []
    escaped = False

    for char in line:
        if escaped:
            if char == "n":
                current.append("\n")
            else:
                current.append(char)
            escaped = False
        elif char == "\\":
            escaped = True
        elif char == "|":
            fields.append("".join(current))
            current = []
        else:
            current.append(char)

    # Preserve a trailing backslash if encountered at end of line
    if escaped:
        current.append("\\")

    fields.append("".join(current))
    return fields


# --------------- Persistent Storage Functions ---------------

def load_tasks(file_path=TASKS_FILE):
    """
    Loads saved tasks from a plain UTF-8 text file.
    Returns a tuple: (tasks_list, loaded_ok).
    - Missing file: safe first launch -> returns ([], True).
    - Unreadable file (PermissionError, UnicodeDecodeError, OSError) -> returns ([], False).
    - Malformed individual lines -> skipped with warnings while preserving valid records.
    """
    tasks = []
    seen_ids = set()

    if not os.path.exists(file_path):
        print("No saved tasks file found. Starting with an empty task list.")
        return tasks, True

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_number, raw_line in enumerate(file, start=1):
                line = raw_line.rstrip("\r\n")

                # Skip empty or whitespace-only lines cleanly
                if not line.strip():
                    continue

                fields = split_escaped_line(line)
                if len(fields) != 4:
                    print(f"Warning: Skipping malformed record on line {line_number}.")
                    continue

                raw_id, raw_status, title, description = fields

                # Validate task ID
                try:
                    task_id = int(raw_id.strip())
                    if task_id <= 0:
                        raise ValueError("Task ID must be positive.")
                except ValueError:
                    print(f"Warning: Invalid task ID on line {line_number}. Skipping record.")
                    continue

                if task_id in seen_ids:
                    print(f"Warning: Duplicate task ID {task_id} on line {line_number}. Skipping record.")
                    continue

                # Validate completion status
                status_text = raw_status.strip()
                if status_text == "True":
                    completed = True
                elif status_text == "False":
                    completed = False
                else:
                    print(f"Warning: Invalid status on line {line_number}. Skipping record.")
                    continue

                # Validate title
                clean_title = title.strip()
                if not clean_title:
                    print(f"Warning: Empty task title on line {line_number}. Skipping record.")
                    continue

                seen_ids.add(task_id)
                tasks.append(Task(task_id, clean_title, description, completed=completed))

    except (PermissionError, UnicodeDecodeError, OSError) as error:
        print(f"Error: Could not read tasks from '{file_path}': {error}")
        print("Existing file data will be preserved. Modifications are disabled until the file can be read.")
        return [], False

    return tasks, True


def save_tasks(tasks, file_path=TASKS_FILE):
    """
    Saves all tasks to a plain UTF-8 text file (one task per line).
    Returns True if saving succeeds, or False if an error occurs.
    """
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            for task in tasks:
                line = "|".join([
                    str(task.task_id),
                    str(bool(task.completed)),
                    escape_field(task.title),
                    escape_field(task.description),
                ])
                file.write(line + "\n")
        return True
    except (PermissionError, OSError) as error:
        print(f"Error: Could not save tasks to '{file_path}': {error}")
        return False


def get_next_task_id(tasks):
    """
    Calculates the next unique task ID from the maximum existing ID + 1.
    """
    if not tasks:
        return 1
    return max(task.task_id for task in tasks) + 1


# --------------- Core Persistent CRUD Functions ---------------

def add_task(tasks, task_id, title, description="", file_path=TASKS_FILE, allow_save=True):
    """
    Creates a new Task object, appends it to tasks, and saves changes to disk.
    Blocks modification if existing storage failed to load, and rolls back if saving fails.
    """
    if not allow_save:
        print("Error: Cannot add task because existing saved tasks could not be loaded.")
        return None

    new_task = Task(task_id, title, description)
    tasks.append(new_task)

    if save_tasks(tasks, file_path):
        print(f"Task '{title}' added and saved successfully (ID: {task_id}).")
        return new_task

    # Keep in-memory state consistent if disk write failed
    tasks.pop()
    print(f"Task '{title}' could not be saved and was not added.")
    return None


def view_tasks(tasks):
    """
    Displays all tasks currently in the tasks list.
    If the list is empty, displays a friendly notice.
    """
    print("\n--- Current Tasks ---")
    if not tasks:
        print("No tasks found. Your task list is empty.")
        return

    for task in tasks:
        print(task)
    print("---------------------\n")


def mark_task_completed(tasks, task_id, file_path=TASKS_FILE, allow_save=True):
    """
    Searches for a task by ID, marks it completed, and saves changes to disk.
    Blocks modification if existing storage failed to load.
    Does not toggle a completed task back to pending.
    """
    if not allow_save:
        print("Error: Cannot update task because existing saved tasks could not be loaded.")
        return False

    for task in tasks:
        if task.task_id == task_id:
            if task.completed:
                print(f"Task ID {task_id} is already marked as completed.")
                return True

            task.completed = True
            if save_tasks(tasks, file_path):
                print(f"Task '{task.title}' (ID: {task_id}) marked as completed and saved.")
                return True

            # Roll back in-memory status if disk write failed
            task.completed = False
            print(f"Task ID {task_id} could not be saved as completed.")
            return False

    print(f"Task ID {task_id} not found. Please check the ID and try again.")
    return False


def delete_task(tasks, task_id, file_path=TASKS_FILE, allow_save=True):
    """
    Searches for a task by ID, removes it from the list, and saves changes to disk.
    Blocks modification if existing storage failed to load.
    """
    if not allow_save:
        print("Error: Cannot delete task because existing saved tasks could not be loaded.")
        return False

    for index, task in enumerate(tasks):
        if task.task_id == task_id:
            removed_task = tasks.pop(index)
            if save_tasks(tasks, file_path):
                print(f"Task '{removed_task.title}' (ID: {task_id}) deleted and saved successfully.")
                return True

            # Restore task in memory if disk write failed
            tasks.insert(index, removed_task)
            print(f"Task ID {task_id} could not be deleted because saving failed.")
            return False

    print(f"Task ID {task_id} not found. Nothing was deleted.")
    return False


# --------------- Interactive Menu Loop ---------------

def main():
    """
    Main entry point for the Persistent Task Manager application.
    Loads saved tasks on startup and runs the interactive menu loop.
    """
    print("=== Welcome to the Persistent Task Manager ===")

    # Load saved tasks from tasks.txt when application starts
    tasks, loaded_ok = load_tasks()
    next_task_id = get_next_task_id(tasks)

    while True:
        print("\n--- Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        # Re-check file readability if initial load failed so fixed files recover cleanly
        if choice in {"1", "2", "3", "4"} and not loaded_ok:
            tasks, loaded_ok = load_tasks()
            if not loaded_ok:
                print("Operation blocked: Please resolve the file read error before accessing or modifying tasks.")
                continue
            next_task_id = get_next_task_id(tasks)

        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Task title cannot be empty. Task not added.")
            else:
                description = input("Enter task description (optional): ").strip()
                created_task = add_task(
                    tasks,
                    next_task_id,
                    title,
                    description,
                    allow_save=loaded_ok,
                )
                if created_task is not None:
                    next_task_id += 1

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            raw_id = input("Enter task ID to mark as completed: ").strip()
            try:
                task_id = int(raw_id)
                if task_id <= 0:
                    print("Error: Task ID must be a positive number greater than 0.")
                else:
                    mark_task_completed(tasks, task_id, allow_save=loaded_ok)
            except ValueError:
                print(f"Error: '{raw_id}' is not a valid task ID. Please enter a valid integer.")

        elif choice == "4":
            raw_id = input("Enter task ID to delete: ").strip()
            try:
                task_id = int(raw_id)
                if task_id <= 0:
                    print("Error: Task ID must be a positive number greater than 0.")
                else:
                    delete_task(tasks, task_id, allow_save=loaded_ok)
            except ValueError:
                print(f"Error: '{raw_id}' is not a valid task ID. Please enter a valid integer.")

        elif choice == "5":
            print("Exiting Persistent Task Manager. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
