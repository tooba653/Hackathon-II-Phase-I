# Data Model: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-01-01

## Entity: Todo

Represents a single task item.

### Attributes

| Attribute   | Type    | Description                                    |
|-------------|---------|------------------------------------------------|
| `id`        | `int`   | Unique positive integer, assigned on creation  |
| `title`     | `str`   | Task description (1-500 characters)            |
| `completed` | `bool`  | Whether the task is done (default: False)      |

### Validation Rules

- `id`: Must be positive, unique within the session
- `title`: Must be non-empty, trimmed of leading/trailing whitespace
- `completed`: Boolean, defaults to False

### State Transitions

```
[Created] --mark_complete--> [Completed]
[Completed] --mark_incomplete--> [Created]
[Created/Completed] --update--> [Created/Completed with new title]
[Created/Completed] --delete--> [Removed from list]
```

### Python Implementation (src/models/todo.py)

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """Represents a single todo item."""

    id: int
    title: str
    completed: bool = False
    created_at: Optional[datetime] = None

    def __post_init__(self) -> None:
        """Validate and normalize data after initialization."""
        self.title = self.title.strip()
        if not self.title:
            raise ValueError("Todo title cannot be empty")
        if self.id < 1:
            raise ValueError("Todo ID must be positive")
```

### Storage Structure

```python
# In-memory todo list (src/services/todo_service.py)
todos: list[Todo] = []  # List maintaining insertion order
```

### Key Operations (Service Layer)

| Operation | Method | Parameters | Returns | Raises |
|-----------|--------|------------|---------|--------|
| Create todo | `add()` | title: str | Todo | ValueError if title empty |
| Get all todos | `list_all()` | None | list[Todo] | None |
| Get todo by ID | `get()` | id: int | Optional[Todo] | None |
| Mark complete | `mark_complete()` | id: int | Todo | TodoNotFoundError |
| Mark incomplete | `mark_incomplete()` | id: int | Todo | TodoNotFoundError |
| Update title | `update()` | id: int, title: str | Todo | TodoNotFoundError, ValueError |
| Delete todo | `delete()` | id: int | None | TodoNotFoundError |

### Error Types

```python
class TodoNotFoundError(ValueError):
    """Raised when a todo ID is not found."""
    pass
```
