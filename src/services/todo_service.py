"""Todo service module for business logic."""

from datetime import datetime
from typing import Optional

from src.models.todo import Todo


class TodoNotFoundError(ValueError):
    """Raised when a todo ID is not found."""

    def __init__(self, todo_id: int) -> None:
        """Initialize the error with the missing todo ID.

        Args:
            todo_id: The ID that was not found.
        """
        self.todo_id = todo_id
        super().__init__(f"Todo with ID {todo_id} not found")


class TodoService:
    """Service class for managing todos in memory.

    Provides CRUD operations for todo items with session-based persistence.
    """

    def __init__(self) -> None:
        """Initialize the todo service with an empty list and ID counter."""
        self._todos: list[Todo] = []
        self._next_id: int = 1

    def add(self, title: str) -> Todo:
        """Create a new todo with the given title.

        Args:
            title: The todo title (will be stripped of whitespace).

        Returns:
            The newly created Todo.

        Raises:
            ValueError: If the title is empty after stripping.
        """
        title = title.strip()
        if not title:
            raise ValueError("Todo title cannot be empty")

        todo = Todo(
            id=self._next_id,
            title=title,
            completed=False,
            created_at=datetime.utcnow()
        )
        self._next_id += 1
        self._todos.append(todo)
        return todo

    def list_all(self) -> list[Todo]:
        """Return all todos in insertion order.

        Returns:
            List of all todos.
        """
        return self._todos.copy()

    def get(self, todo_id: int) -> Optional[Todo]:
        """Retrieve a todo by its ID.

        Args:
            todo_id: The ID of the todo to retrieve.

        Returns:
            The Todo if found, None otherwise.
        """
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def mark_complete(self, todo_id: int) -> Todo:
        """Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete.

        Returns:
            The updated Todo.

        Raises:
            TodoNotFoundError: If the todo ID is not found.
            ValueError: If the todo is already complete.
        """
        todo = self.get(todo_id)
        if todo is None:
            raise TodoNotFoundError(todo_id)
        if todo.completed:
            raise ValueError(f'Todo "{todo.title}" is already complete')
        todo.completed = True
        return todo

    def mark_incomplete(self, todo_id: int) -> Todo:
        """Mark a todo as incomplete.

        Args:
            todo_id: The ID of the todo to mark incomplete.

        Returns:
            The updated Todo.

        Raises:
            TodoNotFoundError: If the todo ID is not found.
            ValueError: If the todo is already incomplete.
        """
        todo = self.get(todo_id)
        if todo is None:
            raise TodoNotFoundError(todo_id)
        if not todo.completed:
            raise ValueError(f'Todo "{todo.title}" is already incomplete')
        todo.completed = False
        return todo

    def update(self, todo_id: int, new_title: str) -> Todo:
        """Update a todo's title.

        Args:
            todo_id: The ID of the todo to update.
            new_title: The new title (will be stripped of whitespace).

        Returns:
            The updated Todo.

        Raises:
            TodoNotFoundError: If the todo ID is not found.
            ValueError: If the new title is empty after stripping.
        """
        new_title = new_title.strip()
        if not new_title:
            raise ValueError("New title cannot be empty")

        todo = self.get(todo_id)
        if todo is None:
            raise TodoNotFoundError(todo_id)
        todo.title = new_title
        return todo

    def delete(self, todo_id: int) -> None:
        """Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete.

        Raises:
            TodoNotFoundError: If the todo ID is not found.
        """
        for i, todo in enumerate(self._todos):
            if todo.id == todo_id:
                del self._todos[i]
                return
        raise TodoNotFoundError(todo_id)
