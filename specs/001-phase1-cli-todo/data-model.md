# Data Model: Phase I CLI Todo Application

**Date**: 2025-12-30
**Feature**: Phase I CLI Todo Application

## Task Entity

### Overview

The Task entity represents a single todo item in the in-memory task list. Each task has a unique identifier, a description, and a completion status.

### Attributes

| Attribute | Type | Validation | Default | Description |
|-----------|------|------------|---------|-------------|
| `id` | int | Must be positive integer, unique | Auto-assigned | Sequential identifier, never reused |
| `description` | str | Non-empty after whitespace trimming | Required | User-provided task description |
| `status` | str | Must be "complete" or "incomplete" | "incomplete" | Task completion state |

### Validation Rules

**ID Validation**:
- Must be a positive integer (greater than 0)
- Must be unique across all tasks (enforced by generation strategy)
- Cannot be changed after creation
- Never reused after deletion

**Description Validation**:
- Cannot be empty string after `strip()` is applied
- Leading and trailing whitespace must be trimmed
- Can contain any characters (including spaces, special characters, unicode, emojis)
- Can be any length (no enforced maximum, though display should handle >200 chars gracefully)

**Status Validation**:
- Must be exactly "complete" or "incomplete" (case-sensitive)
- Defaults to "incomplete" at creation
- Can be toggled between the two valid states

### State Transitions

```
Creation → "incomplete"
"incomplete" → "complete" (mark_complete operation)
"complete" → "incomplete" (mark_incomplete operation)
```

No other transitions are valid. Status cannot be set to invalid values.

### Lifecycle

```
1. Task is created with auto-generated ID, user-provided description, status="incomplete"
2. Task may be updated (description change only)
3. Task may be deleted (permanent removal from in-memory storage)
4. Task status may be toggled between "complete" and "incomplete"
5. All tasks are lost when application exits (in-memory only)
```

## TaskStorage Entity

### Overview

The TaskStorage entity manages the in-memory collection of tasks. It provides CRUD operations and handles task ID generation.

### Attributes

| Attribute | Type | Initial Value | Description |
|-----------|------|---------------|-------------|
| `tasks` | List[Task] | Empty list | Ordered list of all task objects |
| `next_id` | int | 0 | Counter for generating next unique task ID |

### Operations

| Operation | Parameters | Returns | Description |
|-----------|------------|---------|-------------|
| `add_task(description)` | str (trimmed, non-empty) | Task | Creates and stores new task, returns Task object |
| `get_all_tasks()` | None | List[Task] | Returns list of all tasks in creation order |
| `get_task_by_id(task_id)` | int | Task or None | Returns task if found, None otherwise |
| `update_task(task_id, new_description)` | int, str | bool | True if updated, False if not found |
| `delete_task(task_id)` | int | bool | True if deleted, False if not found |
| `mark_complete(task_id)` | int | bool | True if marked, False if not found |
| `mark_incomplete(task_id)` | int | bool | True if marked, False if not found |
| `is_empty()` | None | bool | True if no tasks, False otherwise |

### Operation Semantics

**add_task(description)**:
1. Increment `next_id` by 1
2. Create new Task with `id=next_id`, `description=description`, `status="incomplete"`
3. Append task to `tasks` list
4. Return newly created Task object

**get_all_tasks()**:
- Returns copy of `tasks` list (prevents direct modification)
- Maintains creation order (first task is index 0)

**get_task_by_id(task_id)**:
- Iterate through `tasks` list
- Return Task object if matching `id` found
- Return None if no match found
- O(n) time complexity where n = number of tasks

**update_task(task_id, new_description)**:
- Call `get_task_by_id()` to find task
- If found, update task's `description` attribute
- Return True if found and updated, False otherwise
- Validates `new_description` is non-empty before updating

**delete_task(task_id)**:
- Iterate through `tasks` list to find task
- If found, remove task from list using `list.remove()` or index
- Return True if found and deleted, False otherwise
- Does NOT decrement `next_id` counter (IDs never reused)

**mark_complete(task_id)**:
- Call `get_task_by_id()` to find task
- If found, set task's `status` to "complete"
- Return True if found and marked, False otherwise

**mark_incomplete(task_id)**:
- Call `get_task_by_id()` to find task
- If found, set task's `status` to "incomplete"
- Return True if found and marked, False otherwise

**is_empty()**:
- Return True if `len(tasks) == 0`
- Return False otherwise

## Relationships

No entity relationships exist in Phase I. Each Task is independent. There are no:
- User entities (single user only, no authentication)
- Category entities (no categories feature)
- Tag/label entities (no tagging feature)
- Task dependencies (tasks do not reference other tasks)

## Constraints

From specification:

- Tasks exist only during program execution
- Closing application clears all tasks
- Each task must have a unique identifier during runtime
- Task IDs are sequential integers starting from 1
- No persistent storage mechanisms (databases, files)
- Single user only - no multi-user support
- Maximum of 1000 tasks in memory (performance constraint)

## Usage Example

```python
# Storage creation
storage = TaskStorage()

# Add tasks
task1 = storage.add_task("Buy groceries")        # id=1
task2 = storage.add_task("Walk the dog")        # id=2

# Get all tasks
all_tasks = storage.get_all_tasks()           # Returns [task1, task2]

# Update task
storage.update_task(1, "Buy groceries and milk")

# Toggle status
storage.mark_complete(1)                      # task1.status = "complete"

# Delete task
storage.delete_task(2)                        # task2 removed

# ID does not reuse
task3 = storage.add_task("Clean house")        # id=3 (not id=2)
```

## Performance Characteristics

| Operation | Time Complexity | Space Impact |
|-----------|----------------|---------------|
| add_task | O(1) | O(1) per task |
| get_all_tasks | O(n) | O(1) for returned list |
| get_task_by_id | O(n) | O(1) |
| update_task | O(n) | O(1) |
| delete_task | O(n) | O(1) for removal |
| mark_complete | O(n) | O(1) |
| mark_incomplete | O(n) | O(1) |
| is_empty | O(1) | O(1) |

Where n = number of tasks (up to 1000 per success criteria SC-002 and SC-006).

## Edge Cases Handling

From specification edge cases:

1. **Non-numeric task ID input**:
   - Handled at CLI layer before calling storage operations
   - Use try/except on int() conversion

2. **Very long task descriptions (>1000 characters)**:
   - No enforced limit in data model
   - Display layer must handle long descriptions gracefully (word wrap or truncation)

3. **Special characters (emojis, unicode)**:
   - Python strings handle unicode natively
   - No special handling required

4. **Maximum task count**:
   - No enforced limit in data model
   - Success criteria specifies up to 1000 tasks as performance target

5. **Mixed whitespace and tabs**:
   - `strip()` removes all leading/trailing whitespace (spaces, tabs, newlines)
   - Internal whitespace preserved
