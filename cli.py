"""
CLI display and user input handling for the Todo application.
"""

def display_menu():
    """
    Shows 7 menu options: view, add, update, delete, complete, incomplete, exit
    """
    print("\n=== Todo Application ===")
    print("1. View all tasks")
    print("2. Add a new task")
    print("3. Update a task")
    print("4. Delete a task")
    print("5. Mark task as complete")
    print("6. Mark task as incomplete")
    print("7. Exit")
    print("========================")


def get_menu_selection():
    """
    Gets and returns user's menu choice as a string ('1'-'7')
    """
    choice = input("Enter your selection (1-7): ").strip()
    return choice


def display_error(message):
    """
    Displays error messages with clear formatting
    """
    print(f"\n❌ ERROR: {message}")


def prompt_continue():
    """
    Pauses execution to allow user to read output before returning to menu
    """
    input("\nPress Enter to continue...")


def get_task_description():
    """
    Gets task description from user with whitespace trimming and non-empty validation
    Returns the description if valid, None if empty after trimming
    """
    description = input("Enter task description: ").strip()

    # Validate that description is not empty after trimming
    if not description:
        return None

    return description


def get_task_id():
    """
    Gets task ID from user, handles conversion to int with try/except
    Returns the ID if valid, None if conversion fails
    """
    try:
        task_input = input("Enter task ID: ").strip()
        task_id = int(task_input)
        return task_id
    except ValueError:
        return None


def display_tasks(tasks):
    """
    Formats and displays task list with ID column (width 3), status column (width 12),
    description column using f-strings.
    """
    if not tasks:
        print("\nNo tasks found. Add a task to get started.")
        return

    print("\nTask List:")
    print(f"{'ID':<3} {'Status':<12} {'Description'}")
    print("-" * 50)

    for task in tasks:
        status = task.status
        description = task.description
        print(f"{task.id:<3} {status:<12} {description}")