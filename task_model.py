"""
Task data model and in-memory storage for the CLI Todo application.
"""

class Task:
    """
    Represents a single task with id, description, and status attributes.
    """
    def __init__(self, task_id, description):
        self.id = task_id
        self.description = description
        self.status = "incomplete"  # Default status is incomplete


class TaskStorage:
    """
    Manages in-memory list of tasks, provides CRUD operations.
    """
    def __init__(self):
        self.tasks = []  # List to store tasks
        self.next_id = 0  # Counter for generating unique IDs

    def add_task(self, description):
        """
        Adds a new task with incremented ID, creates Task object, appends to list.
        Returns the created Task object.
        """
        self.next_id += 1
        task = Task(self.next_id, description)
        self.tasks.append(task)
        return task

    def get_all_tasks(self):
        """
        Returns a copy of the tasks list.
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id):
        """
        Iterates through tasks, returns Task object if found, None otherwise.
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id, new_description):
        """
        Validates description, updates task, returns True if successful, False otherwise.
        """
        if not new_description or not new_description.strip():
            return False

        task = self.get_task_by_id(task_id)
        if task:
            task.description = new_description.strip()
            return True
        return False

    def delete_task(self, task_id):
        """
        Removes task by ID, returns True if successful, False otherwise.
        Does not reuse IDs after deletion.
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False

    def mark_complete(self, task_id):
        """
        Sets task status to 'complete', returns True if successful, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.status = "complete"
            return True
        return False

    def mark_incomplete(self, task_id):
        """
        Sets task status to 'incomplete', returns True if successful, False otherwise.
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.status = "incomplete"
            return True
        return False

    def is_empty(self):
        """
        Checks if tasks list is empty, returns True if empty, False otherwise.
        """
        return len(self.tasks) == 0