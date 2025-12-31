# Quickstart Guide: Phase I CLI Todo Application

**Feature**: Phase I CLI Todo Application
**Date**: 2025-12-30
**Status**: Ready for Implementation

## Prerequisites

- Python 3.13 or higher installed
- Command-line interface (terminal) access
- No external dependencies required (standard library only)

## Installation

No installation required. Clone or navigate to the repository root directory:

```bash
cd /path/to/Todo-App
```

## Running the Application

Once implementation is complete, run:

```bash
python todo_cli.py
```

The application will display the main menu:

```
=== TODO LIST ====

1. View Tasks
2. Add Task
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Select option (1-7):
```

## Feature Walkthrough

### 1. Add Task (P1 - MVP Feature)

**Purpose**: Create a new task in your todo list.

**Steps**:
1. Select option `2` from main menu
2. Enter task description when prompted
3. Task is added and confirmation displayed

**Example**:

```
Select option (1-7): 2
Enter task description: Buy groceries
Task added successfully! Task ID: 1
```

**Validating**: Add a task, then view tasks to confirm it appears with ID, description, and "incomplete" status.

### 2. View Tasks (P1 - MVP Feature)

**Purpose**: Display all tasks in your todo list.

**Steps**:
1. Select option `1` from main menu
2. View all tasks with IDs, descriptions, and completion status

**Example**:

```
Select option (1-7): 1
=== TASKS ====
  ID | Status      | Description
   1 | incomplete  | Buy groceries
   2 | complete     | Walk the dog
```

**Validating**: Add multiple tasks, then view to confirm all display correctly with proper alignment and statuses.

### 3. Update Task (P2)

**Purpose**: Change the description of an existing task.

**Steps**:
1. Select option `3` from main menu
2. Enter task ID to update
3. Enter new task description
4. Task is updated and confirmation displayed

**Example**:

```
Select option (1-7): 3
Enter task ID: 1
Enter new description: Buy groceries and milk
Task updated successfully!
```

**Validating**: Create a task, update it, then view tasks to confirm description changed.

### 4. Delete Task (P2)

**Purpose**: Remove a task from your todo list.

**Steps**:
1. Select option `4` from main menu
2. Enter task ID to delete
3. Task is removed and confirmation displayed

**Example**:

```
Select option (1-7): 4
Enter task ID: 2
Task deleted successfully!
```

**Validating**: Create multiple tasks, delete one, then view to confirm deleted task no longer appears. Add a new task to confirm IDs are not reused.

### 5. Mark Complete/Incomplete (P2)

**Purpose**: Toggle task completion status.

**Steps**:
1. Select option `5` (Mark Complete) or `6` (Mark Incomplete) from main menu
2. Enter task ID to mark
3. Task status is updated and confirmation displayed

**Example**:

```
Select option (1-7): 5
Enter task ID: 1
Task marked as complete!
```

**Validating**: Create a task, mark it complete, view to confirm status changed. Then mark it incomplete and view again to confirm.

### 6. Exit Application

**Purpose**: Close the application (all tasks will be lost).

**Steps**:
1. Select option `7` from main menu
2. Application exits

**Note**: All tasks are stored in memory only. Exiting the application clears all tasks. This is expected behavior for Phase I.

## Error Handling Examples

### Invalid Task ID

```
Select option (1-7): 3
Enter task ID: 999
Error: Task with ID 999 not found
```

### Empty Task Description

```
Select option (1-7): 2
Enter task description:
Error: Task description cannot be empty
```

### Invalid Menu Selection

```
Select option (1-7): 99
Error: Invalid selection. Please try again.
```

### Empty Task List

```
Select option (1-7): 1
No tasks found. Add a task to get started.
```

## Validation Checklist

Use this checklist to validate Phase I implementation against specification:

- [ ] **Add Task**: Can add task with valid description
- [ ] **Add Task Error**: Empty description shows error
- [ ] **Add Task Whitespace**: Leading/trailing whitespace trimmed
- [ ] **View Tasks**: All tasks display with ID, description, status
- [ ] **View Empty List**: "No tasks found" message shown
- [ ] **Update Task**: Can update existing task description
- [ ] **Update Task Invalid**: Non-existent ID shows error
- [ ] **Update Task Empty**: Empty description rejected
- [ ] **Delete Task**: Can delete existing task
- [ ] **Delete Task Invalid**: Non-existent ID shows error
- [ ] **Delete Task ID Reuse**: New tasks get new IDs after deletion
- [ ] **Mark Complete**: Can mark task as complete
- [ ] **Mark Incomplete**: Can mark task as incomplete
- [ ] **Mark Invalid**: Non-existent ID shows error for both operations
- [ ] **Return to Menu**: All operations return to main menu
- [ ] **Exit Application**: Option 7 exits cleanly

## Performance Validation

### Success Criteria Validation

- **SC-001**: Add task in 3 interactions (menu selection + description + return to menu)
- **SC-002**: View all tasks under 2 seconds (test with up to 1000 tasks)
- **SC-003**: All valid operations succeed when provided valid input
- **SC-004**: All invalid inputs show clear error messages
- **SC-005**: Full workflow (add 3, mark 1 complete, delete 1, view) under 2 minutes
- **SC-006**: Application responsive with up to 1000 tasks
- **SC-007**: Display formatting correct for up to 200 character descriptions

### Stress Test

To test with 1000 tasks (for SC-002 and SC-006):

```python
# In Python, after starting application, add many tasks:
# (This is manual validation - automation not required for Phase I)
```

Manually add tasks until reaching 1000, then test view operations and confirm performance remains acceptable (<2 seconds).

## Common Issues

**Issue**: Application won't start

**Solution**: Ensure Python 3.13+ is installed and you're running from correct directory with `todo_cli.py` file present.

**Issue**: Task not appearing after add

**Solution**: Check you selected "View Tasks" (option 1) after adding. Confirm description was non-empty.

**Issue**: Task ID shows as not found

**Solution**: View all tasks first to see valid IDs. Confirm you're entering correct numeric ID.

**Issue**: Tasks lost after restarting application

**Solution**: This is expected behavior for Phase I. All tasks are in-memory only and cleared on exit. This is by design - Phase I has no persistence.

## Next Steps

After validating all features work correctly, proceed to Phase II specification when ready to add persistence and web frontend.

**Note**: Phase I is complete when:
- All five basic features work correctly
- The application runs successfully in the terminal
- All success criteria are met
- The project follows the defined structure and rules
