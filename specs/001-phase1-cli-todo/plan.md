# Implementation Plan: Phase I CLI Todo Application

**Branch**: `001-phase1-cli-todo` | **Date**: 2025-12-30 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-phase1-cli-todo/spec.md`

## Summary

Phase I implements an in-memory Python console application for basic task management. The application provides a menu-driven interface for adding, viewing, updating, deleting, and marking tasks as complete or incomplete. All data is stored in memory only during program execution and is cleared when the application exits. The implementation follows Spec-Driven Development methodology and strictly adheres to Phase I technology constraints (Python 3.13+, standard library only, no persistence).

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory only (list of task objects)
**Testing**: No testing framework required for Phase I
**Target Platform**: Any platform with Python 3.13+ installed
**Project Type**: Single project (console application)
**Performance Goals**: View all tasks under 2 seconds (up to 1000 tasks), full workflow under 2 minutes
**Constraints**: In-memory only, no persistent storage, no external libraries, single user, single session
**Scale/Scope**: Up to 1000 tasks in memory, single user, single session

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### I. Spec-Driven Development
- **Status**: PASS
- **Verification**: Plan derived strictly from approved Phase I specification (spec.md). No features invented beyond spec requirements.
- **Compliance**: All implementation decisions traceable to FR-001 through FR-012.

### II. Agent Behavior Rules
- **Status**: PASS
- **Verification**: Plan describes HOW to implement, not WHAT to implement. No manual coding, no feature invention, no deviation from spec.
- **Compliance**: Plan defines implementation approach for approved features only.

### III. Phase Governance
- **Status**: PASS
- **Verification**: Phase I scope strictly bounded. No features from Phases II-V included.
- **Compliance**: Technology constraints match Phase I only (Python console, in-memory, standard library).

### IV. Technology Constraints
- **Status**: PASS
- **Verification**: Python 3.13+, in-memory storage, standard library only. No databases, files, frameworks, or external services.
- **Compliance**: All technical decisions align with Phase I constraints.

### V. Quality Principles
- **Status**: PASS
- **Verification**: Clean architecture with clear separation of concerns (task model, CLI, app logic). Deterministic behavior (same inputs produce same outputs).
- **Compliance**: Module separation ensures single responsibility per component.

**Overall Constitution Check**: PASS - All gates cleared. Proceeding to Phase 0 research and Phase 1 design.

## Project Structure

### Documentation (this feature)

```text
specs/001-phase1-cli-todo/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output - N/A for console app
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
todo_cli.py            # Main application entry point
task_model.py           # Task data model and in-memory storage
cli.py                  # CLI display and user input handling
app.py                  # Application logic and menu orchestration
```

**Structure Decision**: Flat project structure with four modules. Single project type (console application). No backend/frontend separation needed. All files at repository root for simplicity. Modules reflect clear separation of concerns: task model (data), CLI (presentation), app (logic), main entry point (orchestration).

## Complexity Tracking

> No constitution violations - this table intentionally left empty.

## Phase 0: Research

### Research Tasks

Since Phase I uses only the Python standard library with well-defined requirements, no external research is needed. All technical decisions are straightforward and documented in this plan.

**Research Findings**:

1. **In-Memory Storage Strategy**:
   - **Decision**: Use Python list to store task objects.
   - **Rationale**: Lists provide ordered storage, O(1) append/access, and O(n) search/delete operations. Adequate for up to 1000 tasks.
   - **Alternatives considered**: Dictionary (better for ID lookup), but list maintains creation order which benefits display.

2. **Task ID Generation**:
   - **Decision**: Maintain a counter variable, increment on each add operation, never reset.
   - **Rationale**: Guarantees unique sequential IDs (1, 2, 3...) as required by spec. Simple to implement.
   - **Alternatives considered**: UUID or hash, but spec requires sequential integers starting from 1.

3. **CLI Input Handling**:
   - **Decision**: Use input() function for user input, strip() for whitespace trimming, int() with try/except for ID conversion.
   - **Rationale**: Standard library functions. Robust error handling through try/except blocks.
   - **Alternatives considered**: argparse library, but external libraries prohibited.

4. **Menu Loop Structure**:
   - **Decision**: while True loop with break on exit option, match-case for Python 3.10+ or if-elif chain for compatibility.
   - **Rationale**: Standard pattern for console applications. Provides clear user flow.
   - **Alternatives considered**: State machine pattern, but unnecessary complexity for 5 operations.

5. **Display Formatting**:
   - **Decision**: f-strings with column alignment using string padding or tabulate approach.
   - **Rationale**: f-strings are Python 3.6+, clean and readable. Padding ensures alignment.
   - **Alternatives considered**: format() method, but f-strings are more modern and concise.

### Research Summary

No external dependencies or unknowns requiring investigation. All technical decisions leverage Python standard library. Research findings consolidated above for Phase 1 design.

## Phase 1: Design & Contracts

### Data Model

See [data-model.md](data-model.md) for detailed Task entity definition, attributes, validation rules, and state transitions.

### Contracts

**Not Applicable**: Console application has no external API contracts. CLI interface is described in this plan and implemented in app.py and cli.py modules.

### Quickstart Guide

See [quickstart.md](quickstart.md) for instructions on running the application and testing all five features.

### Application Architecture

**High-Level Design**:

The application consists of four modules with clear separation of concerns:

1. **task_model.py** (Data Layer):
   - `Task` class: Represents a single task with id, description, status attributes
   - `TaskStorage` class: Manages in-memory list of tasks, provides CRUD operations
   - Responsibility: Data storage and retrieval only

2. **cli.py** (Presentation Layer):
   - Display functions for menu, task list, prompts, messages
   - Input functions for getting user selections and data
   - Responsibility: All user-facing display and input handling

3. **app.py** (Logic Layer):
   - Application class: Orchestrates menu loop, delegates to storage and CLI
   - Command handlers: add_task(), view_tasks(), update_task(), delete_task(), toggle_status()
   - Responsibility: Business logic and workflow coordination

4. **todo_cli.py** (Entry Point):
   - Main function: Instantiates Application, starts menu loop
   - Responsibility: Application bootstrap and lifecycle management

**Data Flow**:

```
User Input (CLI) → app.py validates → task_model.py stores/retrieves → cli.py displays results
```

**Control Flow**:

1. Application starts, displays main menu
2. User selects menu option
3. Application delegates to appropriate handler
4. Handler validates input, calls storage layer
5. Storage layer performs operation
6. Handler calls display layer with results
7. Return to main menu (loop continues)

**Error Handling Strategy**:

1. **Invalid Task ID**:
   - Try/except on int() conversion of user input
   - Validate ID exists in task storage
   - Display clear error message: "Task with ID X not found"

2. **Empty Task List**:
   - Check storage emptiness before display
   - Display clear message: "No tasks found. Add a task to get started."

3. **Empty/Invalid Description**:
   - Validate string is non-empty after whitespace trimming
   - Display clear error message: "Task description cannot be empty"

4. **Invalid Menu Selection**:
   - Validate selection against available options
   - Display clear error message: "Invalid selection. Please try again."

**CLI Control Flow**:

```
while True:
    display_menu()
    selection = get_menu_selection()

    if selection == "view":
        view_tasks()
    elif selection == "add":
        description = get_task_description()
        add_task(description)
    elif selection == "update":
        task_id = get_task_id()
        new_description = get_task_description()
        update_task(task_id, new_description)
    elif selection == "delete":
        task_id = get_task_id()
        delete_task(task_id)
    elif selection == "complete":
        task_id = get_task_id()
        mark_complete(task_id)
    elif selection == "incomplete":
        task_id = get_task_id()
        mark_incomplete(task_id)
    elif selection == "exit":
        break
    else:
        display_error("Invalid selection")

    prompt_continue()
```

**Task ID Generation Strategy**:

- Counter variable initialized to 0 in TaskStorage
- On add_task(): counter += 1; new Task(id=counter, ...)
- Counter never reset or decremented
- IDs are unique, sequential, never reused

**Separation of Responsibilities**:

- **task_model.py**: Knows nothing about CLI or application flow. Pure data operations.
- **cli.py**: Knows nothing about task storage. Pure display and input.
- **app.py**: Knows about both layers but keeps them separate. Orchestration only.
- **todo_cli.py**: Knows only how to start the application.

**Success Criteria Alignment**:

- **SC-001** (add task in 3 interactions): Menu selection + description entry → 2 prompts, + return to menu = 3 interactions
- **SC-002** (view under 2 seconds up to 1000 tasks): Linear iteration through list is O(n), 1000 tasks is negligible for Python
- **SC-003** (100% valid operations succeed): Clear validation paths, no silent failures
- **SC-004** (100% error messages): Try/except on all user inputs, explicit validation checks
- **SC-005** (full workflow under 2 minutes): Menu-driven flow is fast, no waiting operations
- **SC-006** (responsive up to 1000 tasks): List operations are O(n), well within limits
- **SC-007** (correct formatting up to 200 chars): f-string formatting handles variable length

**Constitution Re-Check (Post-Design)**:

All gates still PASS:
- I. Spec-Driven: Design derived from spec requirements only
- II. Agent Behavior: No feature invention, clear implementation approach
- III. Phase Governance: Strict Phase I scope
- IV. Technology Constraints: Standard library only, in-memory storage
- V. Quality Principles: Clear separation of concerns, deterministic behavior

## Next Steps

Proceed to `/sp.tasks` to generate testable tasks from this implementation plan. Tasks will be organized by user story priority (P1 stories first, then P2) to enable incremental delivery and independent testing.

---

**Plan Status**: Complete - Ready for task generation
