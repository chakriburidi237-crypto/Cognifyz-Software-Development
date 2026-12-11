# Cognifyz Software Development Internship
# Level 3 - Task 5: Persistent Task Manager
# Milestone 2: Data Modeling - The Task Class


class Task:
    """
    Represents an individual task in the Persistent Task Manager application.
    """

    def __init__(self, task_id, title, description="", completed=False):
        # Store the task ID, title, description, and completion status
        self.task_id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self):
        """
        Returns a friendly, human-readable string representation of the task.
        """
        status = "Completed" if self.completed else "Pending"

        if self.description:
            return f"[{self.task_id}] {self.title} - {self.description} ({status})"
        return f"[{self.task_id}] {self.title} ({status})"


# Standalone demonstration
if __name__ == "__main__":
    print("=== Task Class Demonstration ===")
    sample_task = Task(1, "Complete Python Assignment", "Finish Task 5 Milestone 2")
    completed_task = Task(2, "Review Task 3", "Check class attributes", completed=True)
    print(sample_task)
    print(completed_task)
