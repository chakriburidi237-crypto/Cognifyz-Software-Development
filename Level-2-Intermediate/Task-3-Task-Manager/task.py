# Cognifyz Software Development Internship
# Level 2 - Task 3: Task Manager
# Milestone 1: Data Modeling - The Task Class

class Task:
    """
    Represents an individual task in the Task Manager application.
    """
    def __init__(self, task_id, title, description=""):
        # Store the task ID, title, and description as instance attributes
        self.task_id = task_id
        self.title = title
        self.description = description
        
        # New tasks start as incomplete by default
        self.completed = False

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
    sample_task = Task(1, "Complete Python Assignment", "Finish Task 3 Milestone 1")
    print(sample_task)
