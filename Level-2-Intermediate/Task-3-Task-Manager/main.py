# Cognifyz Software Development Internship
# Level 2 - Task 3: Task Manager
# Milestone 5: Defensive Input Validation

from task import Task


# --------------- Core CRUD Functions ---------------

def add_task(tasks, task_id, title, description=""):
    """
    Creates a new Task object and appends it to the in-memory tasks list.
    """
    new_task = Task(task_id, title, description)
    tasks.append(new_task)
    print(f"Task '{title}' added successfully (ID: {task_id}).")
    return new_task


def view_tasks(tasks):
    """
    Displays all tasks in the tasks list.
    If the list is empty, displays a friendly notice.
    """
    print("\n--- Current Tasks ---")
    if not tasks:
        print("No tasks found. Your task list is empty.")
        return

    for task in tasks:
        # print(task) automatically calls the Task.__str__() method
        print(task)
    print("---------------------\n")


def mark_task_completed(tasks, task_id):
    """
    Searches for a task by its ID and marks it as completed.
    If the task is already completed, informs the user.
    If the ID does not exist, displays a friendly message.
    """
    for task in tasks:
        if task.task_id == task_id:
            if task.completed:
                print(f"Task ID {task_id} is already marked as completed.")
            else:
                task.completed = True
                print(f"Task '{task.title}' (ID: {task_id}) marked as completed.")
            return

    print(f"Task ID {task_id} not found. Please check the ID and try again.")


def delete_task(tasks, task_id):
    """
    Searches for a task by its ID and removes it from the list.
    If the ID does not exist, displays a friendly message.
    """
    for task in tasks:
        if task.task_id == task_id:
            tasks.remove(task)
            print(f"Task '{task.title}' (ID: {task_id}) deleted successfully.")
            return

    print(f"Task ID {task_id} not found. Nothing was deleted.")


# --------------- Milestone 5: Defensive Interactive Menu ---------------

def main():
    """
    Main entry point for the Task Manager application.
    Manages the task list, auto-incrementing ID counter, and the user menu loop
    with defensive input validation on all user prompts.
    """
    # In-memory list to store Task objects
    tasks = []
    
    # Counter for automatic task ID assignment
    next_task_id = 1

    print("=== Welcome to the Task Manager ===")

    while True:
        # Display available options
        print("\n--- Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            # Validation 1: Reject empty or whitespace-only task titles
            if not title:
                print("Error: Task title cannot be empty. Task not added.")
            else:
                description = input("Enter task description (optional): ").strip()
                add_task(tasks, next_task_id, title, description)
                # Increment next_task_id only after successful task creation
                next_task_id += 1

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            raw_id = input("Enter task ID to mark as completed: ").strip()
            # Validation 2: Safely convert input to an integer and verify positive range
            try:
                task_id = int(raw_id)
                if task_id <= 0:
                    print("Error: Task ID must be a positive number greater than 0.")
                else:
                    mark_task_completed(tasks, task_id)
            except ValueError:
                print(f"Error: '{raw_id}' is not a valid task ID. Please enter a valid integer.")

        elif choice == "4":
            raw_id = input("Enter task ID to delete: ").strip()
            # Validation 3: Safely convert input to an integer and verify positive range
            try:
                task_id = int(raw_id)
                if task_id <= 0:
                    print("Error: Task ID must be a positive number greater than 0.")
                else:
                    delete_task(tasks, task_id)
            except ValueError:
                print(f"Error: '{raw_id}' is not a valid task ID. Please enter a valid integer.")

        elif choice == "5":
            print("Exiting Task Manager. Goodbye!")
            break

        else:
            # Validation 4: Inform user of invalid menu options (non-numeric, decimal, out of range)
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
