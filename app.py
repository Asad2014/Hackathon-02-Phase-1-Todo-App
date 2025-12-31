"""
Application logic and menu orchestration for the Todo application.
"""
from task_model import TaskStorage
from cli import (
    display_menu, get_menu_selection, display_error,
    prompt_continue, get_task_description, get_task_id,
    display_tasks
)


class Application:
    """
    Orchestrates menu loop, delegates to storage and CLI.
    """
    def __init__(self):
        self.storage = TaskStorage()

    def add_task(self):
        """
        Handles adding a new task by getting description and using storage.
        """
        description = get_task_description()

        if description is None:
            display_error("Task description cannot be empty")
            return False

        task = self.storage.add_task(description)
        if task:
            print(f"\n✅ Task added successfully with ID: {task.id}")
            return True
        else:
            display_error("Failed to add task")
            return False

    def view_tasks(self):
        """
        Handles viewing all tasks by getting from storage and displaying.
        """
        if self.storage.is_empty():
            display_error("No tasks found. Add a task to get started.")
            return False

        tasks = self.storage.get_all_tasks()
        display_tasks(tasks)
        return True

    def update_task(self):
        """
        Handles updating a task by getting ID and new description.
        """
        task_id = get_task_id()
        if task_id is None:
            display_error("Invalid task ID. Please enter a numeric ID.")
            return False

        new_description = get_task_description()
        if new_description is None:
            display_error("Task description cannot be empty")
            return False

        success = self.storage.update_task(task_id, new_description)
        if success:
            print(f"\n✅ Task {task_id} updated successfully")
            return True
        else:
            display_error(f"Task with ID {task_id} not found")
            return False

    def delete_task(self):
        """
        Handles deleting a task by getting ID and calling storage.
        """
        task_id = get_task_id()
        if task_id is None:
            display_error("Invalid task ID. Please enter a numeric ID.")
            return False

        success = self.storage.delete_task(task_id)
        if success:
            print(f"\n✅ Task {task_id} deleted successfully")
            return True
        else:
            display_error(f"Task with ID {task_id} not found")
            return False

    def mark_complete(self):
        """
        Handles marking a task as complete by getting ID and calling storage.
        """
        task_id = get_task_id()
        if task_id is None:
            display_error("Invalid task ID. Please enter a numeric ID.")
            return False

        success = self.storage.mark_complete(task_id)
        if success:
            print(f"\n✅ Task {task_id} marked as complete")
            return True
        else:
            display_error(f"Task with ID {task_id} not found")
            return False

    def mark_incomplete(self):
        """
        Handles marking a task as incomplete by getting ID and calling storage.
        """
        task_id = get_task_id()
        if task_id is None:
            display_error("Invalid task ID. Please enter a numeric ID.")
            return False

        success = self.storage.mark_incomplete(task_id)
        if success:
            print(f"\n✅ Task {task_id} marked as incomplete")
            return True
        else:
            display_error(f"Task with ID {task_id} not found")
            return False

    def run(self):
        """
        Contains the main menu loop that displays menu, gets selection, calls appropriate handler.
        """
        while True:
            display_menu()
            selection = get_menu_selection()

            if selection == "1":
                self.view_tasks()
            elif selection == "2":
                self.add_task()
            elif selection == "3":
                self.update_task()
            elif selection == "4":
                self.delete_task()
            elif selection == "5":
                self.mark_complete()
            elif selection == "6":
                self.mark_incomplete()
            elif selection == "7":
                print("\n👋 Goodbye!")
                break
            else:
                display_error("Invalid selection. Please enter a number from 1 to 7.")

            prompt_continue()