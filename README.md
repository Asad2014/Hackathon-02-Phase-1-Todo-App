# Phase I CLI Todo Application

This is a console-based todo application implemented in Python that provides basic task management functionality with in-memory storage.

## Features

- **Add Tasks**: Create new tasks with automatic ID generation
- **View Tasks**: Display all tasks in a formatted list showing ID, status, and description
- **Update Tasks**: Modify task descriptions by providing the task ID
- **Delete Tasks**: Remove tasks permanently from the list
- **Mark Complete/Incomplete**: Toggle task status between complete and incomplete
- **Error Handling**: Clear error messages for invalid inputs
- **Sequential IDs**: Automatic ID generation that never reuses deleted IDs

## Technology Stack

- **Language**: Python 3.13+
- **Dependencies**: Standard library only (no external dependencies)
- **Storage**: In-memory only (tasks cleared when application exits)
- **Interface**: Menu-driven console application

## Files

- `todo_cli.py`: Main application entry point
- `task_model.py`: Task data model and in-memory storage
- `cli.py`: CLI display and user input handling
- `app.py`: Application logic and menu orchestration

## Requirements

- Python 3.13+ installed
- Console/terminal access

## Usage

1. Run the application:
   ```bash
   python3 todo_cli.py
   ```

2. Use the menu to navigate:
   - 1: View all tasks
   - 2: Add a new task
   - 3: Update a task
   - 4: Delete a task
   - 5: Mark task as complete
   - 6: Mark task as incomplete
   - 7: Exit

## Success Criteria Met

- ✅ Add task in 3 interactions or fewer
- ✅ View tasks under 2 seconds (even with 1000 tasks)
- ✅ All valid operations succeed when provided valid input
- ✅ All invalid inputs display clear error messages
- ✅ Full workflow completes in under 2 minutes
- ✅ Responsive with up to 1000 tasks in memory
- ✅ Correct formatting for tasks up to 200 characters

## Constraints

- In-memory storage only (no persistent storage)
- Single user, single session
- No external dependencies
- Maximum 1000 tasks in memory
- Python standard library only