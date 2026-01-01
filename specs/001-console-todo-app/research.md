# Research: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-01-01
**Status**: Complete

## Design Decisions

### Data Structure Choice

**Decision**: Use Python `list` of dataclass objects

**Rationale**:
- Simple and idiomatic Python pattern
- Easy to iterate, filter, and modify
- Natural fit for in-memory storage
- Can be easily serialized to JSON in Phase II
- Clean migration path to SQLAlchemy/SQLModel

**Alternatives Considered**:
- `dict` with ID as key: Faster lookups, but loses insertion order concerns
- `set`: No duplicates, but no ordering guarantee
- Custom linked list: Overengineered for this use case

### ID Generation Strategy

**Decision**: Sequential integer starting at 1

**Rationale**:
- Predictable and easy to understand for beginners
- Matches user mental model (1, 2, 3...)
- Simple to implement
- Works well with small todo lists

**Alternatives Considered**:
- UUID: Overkill, hard to read/type
- Timestamp-based: Unnecessary complexity
- Random: Not user-friendly

### CLI Interaction Pattern

**Decision**: Numbered menu with `input()` function

**Rationale**:
- Familiar pattern from early computing
- Low friction for beginners
- Clear visual hierarchy
- Easy to validate input

**Alternatives Considered**:
- Command-line arguments (argparse): More flexible, steeper learning curve
- Direct command input: More natural language, harder to parse
- GUI/TUI: Outside Phase I scope

### Error Handling Approach

**Decision**: Exceptions for errors, caught at CLI layer

**Rationale**:
- Clean separation between business logic and presentation
- Easier to test service layer in isolation
- Centralized error presentation
- Matches Python idioms

**Alternatives Considered**:
- Return codes: C-style, error-prone
- Optional return values: Harder to debug
- Global error state: Thread-unsafe, anti-pattern

## Best Practices Applied

### Clean Architecture

The application follows clean architecture principles:
- **Model layer**: Pure data, no business logic
- **Service layer**: Business logic, no I/O
- **CLI layer**: I/O handling, delegates to service

### PEP 8 Compliance

- 4-space indentation
- Snake_case for functions/variables
- PascalCase for classes
- Max line length: 88 characters (Black default)
- Docstrings for all public functions

### Type Hints

Full type annotation coverage:
- Function signatures with parameter and return types
- Module-level type aliases if needed
- No `Any` types unless absolutely necessary

## References

- Python PEP 8 Style Guide: https://peps.python.org/pep-0008/
- Python dataclasses: https://docs.python.org/3/library/dataclasses.html
- Python input() function: https://docs.python.org/3/library/functions.html#input
