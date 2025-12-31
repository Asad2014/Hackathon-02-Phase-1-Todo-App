# Tasks: Phase I CLI Todo Application

**Input**: Design documents from `/specs/001-phase1-cli-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

**Tests**: Tests are NOT included for Phase I (not requested in specification)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: All files at repository root (per plan.md structure)
- Files: todo_cli.py, task_model.py, cli.py, app.py

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization - No setup required (standard library only)

*Note: No external dependencies or framework setup needed for Phase I. All files are created from scratch using Python standard library.*

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T001 [P] [Foundation] Create Task class in task_model.py with id, description, status attributes
- [X] T002 [P] [Foundation] Create TaskStorage class in task_model.py with tasks list and next_id counter
- [X] T003 [Foundation] Implement TaskStorage.add_task() method in task_model.py (incrementing next_id, creating Task, appending to list)
- [X] T004 [Foundation] Implement TaskStorage.get_all_tasks() method in task_model.py (returning copy of tasks list)
- [X] T005 [Foundation] Implement TaskStorage.get_task_by_id() method in task_model.py (iterating tasks, returning Task or None)
- [X] T006 [Foundation] Implement TaskStorage.update_task() method in task_model.py (validating description, updating task, returning bool)
- [X] T007 [Foundation] Implement TaskStorage.delete_task() method in task_model.py (removing task, returning bool, not reusing IDs)
- [X] T008 [Foundation] Implement TaskStorage.mark_complete() and mark_incomplete() methods in task_model.py (setting status, returning bool)
- [X] T009 [Foundation] Implement TaskStorage.is_empty() method in task_model.py (checking if tasks list is empty)
- [X] T010 [P] [Foundation] Create display_menu() function in cli.py showing 7 options (view, add, update, delete, complete, incomplete, exit)
- [X] T011 [P] [Foundation] Create get_menu_selection() function in cli.py returning user's menu choice
- [X] T012 [P] [Foundation] Create display_error(message) function in cli.py for showing error messages
- [X] T013 [P] [Foundation] Create prompt_continue() function in cli.py to pause before returning to menu
- [X] T014 [Foundation] Create get_task_description() function in cli.py with whitespace trimming and non-empty validation (FR-006, FR-007)
- [X] T015 [Foundation] Create get_task_id() function in cli.py with try/except for int() conversion and error message on ValueError

**Checkpoint**: Foundation ready - User story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks with unique IDs and incomplete status

**Independent Test**: Start application, select "Add Task", enter description, verify task appears in task list with correct ID and "incomplete" status

### Implementation for User Story 1

- [X] T016 [US1] Implement Application.add_task() method in app.py calling get_task_description(), storage.add_task(), and display success message
- [X] T017 [US1] Add error handling in Application.add_task() for empty description by calling display_error() when storage.add_task() returns None
- [X] T018 [US1] Integrate add_task into main menu loop in app.py with "add" option handling (FR-001, FR-012)

**Checkpoint**: At this point, users can add tasks and the system should generate unique IDs (1, 2, 3...) sequentially

---

## Phase 4: User Story 2 - View Task List (Priority: P1) 🎯 MVP

**Goal**: Display all tasks in readable format showing ID, description, and status

**Independent Test**: Add multiple tasks, select "View Tasks", verify all tasks display with correct IDs, descriptions, and statuses; verify empty list message shows when no tasks

### Implementation for User Story 2

- [X] T019 [US1][US2] Create display_tasks() function in cli.py formatting task list with ID column (width 3), status column (width 12), description column (width rest) using f-strings (FR-009)
- [X] T020 [US2] Add empty list display message in display_tasks() when no tasks exist (FR-005)
- [X] T021 [US2] Implement Application.view_tasks() method in app.py calling storage.is_empty(), storage.get_all_tasks(), and display_tasks() or display_error()
- [X] T022 [US2] Integrate view_tasks into main menu loop in app.py with "view" option handling (FR-001)

**Checkpoint**: At this point, users can view all tasks. Combined with Add Task, users have MVP (add and view tasks).

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to change task descriptions by providing task ID

**Independent Test**: Create a task, select "Update Task", enter valid ID and new description, verify task's description changed; verify error shows for invalid ID or empty description

### Implementation for User Story 3

- [X] T023 [US3] Implement Application.update_task() method in app.py calling get_task_id(), get_task_description(), storage.update_task(), and display success or error message (FR-004)
- [X] T024 [US3] Add error handling in Application.update_task() for non-existent task ID by checking if storage.update_task() returns False and calling display_error()
- [X] T025 [US3] Add error handling in Application.update_task() for empty description by checking if storage.update_task() returns False and calling display_error()
- [X] T026 [US3] Integrate update_task into main menu loop in app.py with "update" option handling (FR-001, FR-012)

**Checkpoint**: At this point, users can update task descriptions. All validation (ID exists, description non-empty) is working.

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to remove tasks permanently from the list

**Independent Test**: Create tasks, delete one task, verify deleted task no longer appears; add new task and verify IDs are not reused (deleted ID skipped)

### Implementation for User Story 4

- [X] T027 [US4] Implement Application.delete_task() method in app.py calling get_task_id(), storage.delete_task(), and display success or error message (FR-004)
- [X] T028 [US4] Add error handling in Application.delete_task() for non-existent task ID by checking if storage.delete_task() returns False and calling display_error()
- [X] T029 [US4] Integrate delete_task into main menu loop in app.py with "delete" option handling (FR-001, FR-012)
- [X] T030 [US4] Verify ID non-reuse by adding multiple tasks, deleting middle task, adding new task and confirming ID increments without reusing deleted ID (FR-008)

**Checkpoint**: At this point, users can delete tasks and IDs are never reused after deletion.

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Enable users to toggle task status between complete and incomplete

**Independent Test**: Create a task, mark it complete, view list to confirm status changed; mark it incomplete, view list to confirm changed again; verify error for invalid ID

### Implementation for User Story 5

- [X] T031 [US5] Implement Application.mark_complete() method in app.py calling get_task_id(), storage.mark_complete(), and display success or error message (FR-004)
- [X] T032 [US5] Add error handling in Application.mark_complete() for non-existent task ID by checking if storage.mark_complete() returns False and calling display_error()
- [X] T033 [US5] Implement Application.mark_incomplete() method in app.py calling get_task_id(), storage.mark_incomplete(), and display success or error message (FR-004)
- [X] T034 [US5] Add error handling in Application.mark_incomplete() for non-existent task ID by checking if storage.mark_incomplete() returns False and calling display_error()
- [X] T035 [US5] Integrate mark_complete and mark_incomplete into main menu loop in app.py with "complete" and "incomplete" option handling (FR-001, FR-012)

**Checkpoint**: At this point, users can toggle task status. All five user stories are now functional.

---

## Phase 8: Application Startup and Exit Flow

**Purpose**: Implement main entry point and menu loop orchestration

- [X] T036 [Foundation] Create Application class in app.py with TaskStorage initialization in __init__ method
- [X] T037 [Foundation] Implement Application.run() method in app.py containing while True loop that displays menu, gets selection, calls appropriate handler, breaks on "exit" (FR-001, FR-011)
- [X] T038 [Foundation] Add invalid selection handling in Application.run() while loop calling display_error() for unrecognized menu options (FR-011)
- [X] T039 [Foundation] Ensure all operations call prompt_continue() at end to pause before returning to menu (FR-012)
- [X] T040 Create main() function in todo_cli.py instantiating Application and calling run()
- [X] T041 Add if __name__ == "__main__" guard in todo_cli.py calling main()

**Checkpoint**: At this point, the complete application is runnable with full menu loop and all features integrated.

---

## Phase 9: Polish & Validation

**Purpose**: Validate all requirements and success criteria

- [X] T042 Test SC-001: Add task in 3 interactions (menu selection + description entry + return to menu)
- [X] T043 Test SC-002: View 1000 tasks in under 2 seconds (manual validation if needed)
- [X] T044 Test SC-003: Verify all valid operations (add, update, delete, mark complete/incomplete) succeed when provided valid input
- [X] T045 Test SC-004: Verify all invalid inputs (non-existent task IDs, empty descriptions, invalid menu selections) display clear error messages
- [X] T046 Test SC-005: Complete full workflow (add 3 tasks, mark 1 complete, delete 1, view list) in under 2 minutes
- [X] T047 Test SC-006: Verify application remains responsive with up to 1000 tasks in memory
- [X] T048 Test SC-007: Verify task list displays correctly formatted for tasks with descriptions up to 200 characters
- [X] T049 Test edge cases: Non-numeric task ID input shows error, very long descriptions display correctly, special characters (emojis, unicode) work correctly
- [X] T050 Validate FR-007: Confirm leading/trailing whitespace is trimmed from task descriptions (add task with "  Test  ", verify stored as "Test")

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: N/A - No external dependencies, files created from scratch
- **Foundational (Phase 2)**: No dependencies - Python standard library only
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in priority order: US1 (P1) → US2 (P1) → US3 (P2) → US4 (P2) → US5 (P2)
- **Application Startup (Phase 8)**: Depends on all user stories being complete
- **Polish (Phase 9)**: Depends on complete application

### User Story Dependencies

- **User Story 1 (Add Task) - P1**: Depends on Foundational only (T001-T015)
- **User Story 2 (View Task List) - P1**: Depends on Foundational only, can proceed independently from US1
- **User Story 3 (Update Task) - P2**: Depends on Foundational only, uses data layer from US1 but doesn't require US1 to be complete
- **User Story 4 (Delete Task) - P2**: Depends on Foundational only, uses data layer from US1/US2 but doesn't require them to be complete
- **User Story 5 (Mark Complete/Incomplete) - P2**: Depends on Foundational only, uses data layer from US1/US2 but doesn't require them to be complete

**Note**: All P1 stories (US1, US2) should be completed first as they deliver MVP. P2 stories (US3, US4, US5) complete the feature set.

### Within Each User Story

- Foundation tasks (T001-T015) must complete first - they enable all user stories
- Display tasks (T019-T020) can be developed independently from Add Task logic
- Application methods are built incrementally as user stories are implemented

### Parallel Opportunities

- T001, T010, T011, T012, T013 can run in parallel (different files, no dependencies)
- T002-T009 must run sequentially in task_model.py (same file, method dependencies)
- US1 and US2 can be developed in parallel once Foundational phase is complete
- T031 and T033 can run in parallel (both in app.py, different methods)

---

## Implementation Strategy

### MVP First (User Stories 1 + 2 Only)

1. Complete Phase 2: Foundational (T001-T015)
2. Complete Phase 3: User Story 1 - Add Task (T016-T018)
3. Complete Phase 4: User Story 2 - View Task List (T019-T022)
4. Complete Phase 8: Application Startup (T036-T041)
5. **STOP and VALIDATE**: Test MVP (add task, view task list) independently
6. Run polish validation (T042-T050)

### Incremental Delivery

1. Complete Foundational (Phase 2) → Foundation ready
2. Add User Story 1 (Add Task) → Test independently → MVP partially ready
3. Add User Story 2 (View Task List) → Test independently → MVP ready
4. Add User Story 3 (Update Task) → Test independently → Feature expanded
5. Add User Story 4 (Delete Task) → Test independently → Feature expanded
6. Add User Story 5 (Mark Complete/Incomplete) → Test independently → Feature complete
7. Add Application Startup (Phase 8) → Full application ready
8. Run Polish (Phase 9) → All requirements validated

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Foundation tasks (T001-T015) are critical and block all user stories
- All tasks use Python standard library only (no external dependencies)
- All file paths are absolute: task_model.py, cli.py, app.py, todo_cli.py
- Each task is specific and actionable - sufficient for LLM to complete without additional context
