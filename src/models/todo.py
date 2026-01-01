"""Todo data model module."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id: Unique positive integer identifier assigned on creation.
        title: Task description (non-empty string).
        completed: Whether the task is done (default: False).
        created_at: Timestamp of when the todo was created.
    """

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
        if self.created_at is None:
            self.created_at = datetime.utcnow()
