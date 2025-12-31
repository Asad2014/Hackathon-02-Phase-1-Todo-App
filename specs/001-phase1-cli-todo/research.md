# Research: Phase I CLI Todo Application

**Date**: 2025-12-30
**Feature**: Phase I CLI Todo Application

## Overview

Phase I uses only Python standard library with well-defined requirements. No external research is needed. All technical decisions leverage built-in Python capabilities.

## Research Findings

### 1. In-Memory Storage Strategy

**Decision**: Use Python list to store task objects.

**Rationale**:
- Lists provide ordered storage (maintains creation order)
- O(1) append and access operations
- O(n) search and delete operations (adequate for up to 1000 tasks)
- Simple to implement and debug
- Built-in iteration support for display

**Alternatives Considered**:
- Dictionary: Better for ID lookup (O(1) vs O(n)), but loses creation order
- OrderedDict: Maintains order + O(1) lookup, but more complex than needed
- Set: Not suitable (tasks need order and duplicate descriptions allowed)

**Conclusion**: List is optimal balance of simplicity and performance for Phase I scope.

### 2. Task ID Generation

**Decision**: Maintain a counter variable, increment on each add operation, never reset.

**Rationale**:
- Guarantees unique sequential IDs (1, 2, 3...) as required by specification
- Simple to implement and understand
- No collisions possible
- Matches user mental model (task 1, task 2, task 3...)

**Alternatives Considered**:
- UUID: Unique but not sequential, more complex
- Hash function: Not guaranteed unique, unpredictable
- Timestamp-based: Not sequential, can have duplicates
- Max existing ID + 1: Requires scanning all tasks on each add

**Conclusion**: Incrementing counter is simplest and matches specification requirements perfectly.

### 3. CLI Input Handling

**Decision**: Use `input()` function for user input, `strip()` for whitespace trimming, `int()` with try/except for ID conversion.

**Rationale**:
- `input()` is built-in blocking input function
- `strip()` handles leading/trailing whitespace (FR-007)
- Try/except on `int()` provides robust error handling for invalid input
- No external dependencies required

**Alternatives Considered**:
- `argparse` library: Powerful but external dependency (prohibited)
- `sys.stdin.read()`: More complex for interactive input
- `getpass` library: For passwords only, not applicable

**Conclusion**: Standard library functions meet all requirements with no external dependencies.

### 4. Menu Loop Structure

**Decision**: While True loop with break on exit option, if-elif chain for command routing.

**Rationale**:
- Standard pattern for console applications
- Clear, readable control flow
- Easy to add/remove menu options
- Supports infinite loop until exit

**Alternatives Considered**:
- match-case (Python 3.10+): More concise but less compatible
- State machine pattern: Unnecessary complexity for 5 operations
- Callback dictionary: More complex than needed

**Conclusion**: While True loop with if-elif chain is optimal for simplicity and compatibility.

### 5. Display Formatting

**Decision**: f-strings with column alignment using string padding.

**Rationale**:
- f-strings are Python 3.6+, modern and readable
- String padding (`:>3` for ID, `:<20` for description) ensures alignment
- Flexible for variable-length descriptions
- No external formatting libraries needed

**Alternatives Considered**:
- `format()` method: More verbose than f-strings
- `%` operator: Old-style, less readable
- `tabulate` library: External dependency (prohibited)
- Fixed-width columns: Poor for variable-length descriptions

**Conclusion**: f-strings with padding provides clean, flexible formatting without dependencies.

## Summary

All technical decisions leverage Python standard library exclusively. No unknowns requiring external research exist. Design is straightforward and fully specified in the implementation plan.

**Key Decisions**:
1. In-memory storage: Python list
2. Task ID generation: Incrementing counter
3. Input handling: input(), strip(), int() with try/except
4. Menu loop: While True with if-elif chain
5. Display formatting: f-strings with padding

All decisions align with Phase I constraints (standard library only, in-memory storage, no external dependencies).
