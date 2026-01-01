"""Todo CLI module for user interaction."""

import signal
import sys
from typing import Optional

from src.models.todo import Todo
from src.services.todo_service import TodoNotFoundError, TodoService


class TodoCLI:
    """CLI controller for the Todo application.

    Handles menu display, user input, and action routing.
    """

    def __init__(self) -> None:
        """Initialize the CLI with a todo service."""
        self._service = TodoService()
        self._running = True

    def run(self) -> None:
        """Run the main application loop."""
        self._setup_signal_handlers()
        while self._running:
            try:
                self._display_menu()
                choice = self._get_input("Enter your choice (1-8): ").strip()
                self._process_choice(choice)
            except KeyboardInterrupt:
                print("\nGoodbye! Have a productive day!")
                break
            except Exception as e:
                print(f"Error: {e}")

    def _setup_signal_handlers(self) -> None:
        """Set up handlers for graceful shutdown."""

        def handle_signal(signum, frame):
            print("\nGoodbye! Have a productive day!")
            sys.exit(0)

        signal.signal(signal.SIGINT, handle_signal)

    def _display_menu(self) -> None:
        """Display the main menu."""
        print("\n=== Todo Application ===")
        print("1. Add todo")
        print("2. View all todos")
        print("3. Mark todo as complete")
        print("4. Mark todo as incomplete")
        print("5. Update todo")
        print("6. Delete todo")
        print("7. Help")
        print("8. Exit")

    def _get_input(self, prompt: str) -> str:
        """Get input from the user.

        Args:
            prompt: The prompt to display.

        Returns:
            The user's input.
        """
        return input(prompt)

    def _process_choice(self, choice: str) -> None:
        """Process the user's menu choice.

        Args:
            choice: The menu option number.
        """
        if choice == "1":
            self._cmd_add()
        elif choice == "2":
            self._cmd_view()
        elif choice == "3":
            self._cmd_mark_complete()
        elif choice == "4":
            self._cmd_mark_incomplete()
        elif choice == "5":
            self._cmd_update()
        elif choice == "6":
            self._cmd_delete()
        elif choice == "7":
            self._cmd_help()
        elif choice == "8":
            self._cmd_exit()
        else:
            print("Invalid choice. Please enter a number 1-8.")

    def _cmd_add(self) -> None:
        """Add a new todo."""
        title = self._get_input("Enter todo title: ").strip()
        if not title:
            print("Error: Todo title cannot be empty.")
            return
        try:
            todo = self._service.add(title)
            print(f'✓ Todo added: "{todo.title}" (ID: {todo.id})')
        except ValueError as e:
            print(f"Error: {e}")

    def _cmd_view(self) -> None:
        """View all todos."""
        todos = self._service.list_all()
        if not todos:
            print("No todos yet. Add one to get started!")
            return

        print("\n=== Your Todos ===")
        incomplete_count = 0
        for todo in todos:
            status = "✓" if todo.completed else "○"
            print(f"[{todo.id}] {status} {todo.title}")
            if not todo.completed:
                incomplete_count += 1

        complete_count = len(todos) - incomplete_count
        print(f"\n{len(todos)} todos ({incomplete_count} incomplete, {complete_count} complete)")

    def _cmd_mark_complete(self) -> None:
        """Mark a todo as complete."""
        todo_id = self._get_todo_id("Enter todo ID to mark complete: ")
        if todo_id is None:
            return
        try:
            todo = self._service.mark_complete(todo_id)
            print(f'✓ Todo marked as complete: "{todo.title}" (ID: {todo.id})')
        except (TodoNotFoundError, ValueError) as e:
            print(f"Error: {e}")

    def _cmd_mark_incomplete(self) -> None:
        """Mark a todo as incomplete."""
        todo_id = self._get_todo_id("Enter todo ID to mark incomplete: ")
        if todo_id is None:
            return
        try:
            todo = self._service.mark_incomplete(todo_id)
            print(f'○ Todo marked as incomplete: "{todo.title}" (ID: {todo.id})')
        except (TodoNotFoundError, ValueError) as e:
            print(f"Error: {e}")

    def _cmd_update(self) -> None:
        """Update a todo's title."""
        todo_id = self._get_todo_id("Enter todo ID to update: ")
        if todo_id is None:
            return
        new_title = self._get_input("Enter new title: ").strip()
        if not new_title:
            print("Error: New title cannot be empty. Todo not updated.")
            return
        try:
            todo = self._service.update(todo_id, new_title)
            print(f'✓ Todo updated: (ID: {todo.id})')
        except (TodoNotFoundError, ValueError) as e:
            print(f"Error: {e}")

    def _cmd_delete(self) -> None:
        """Delete a todo."""
        todo_id = self._get_todo_id("Enter todo ID to delete: ")
        if todo_id is None:
            return
        try:
            # Get todo before deleting to show title
            todo = self._service.get(todo_id)
            if todo:
                self._service.delete(todo_id)
                print(f'✓ Todo deleted: "{todo.title}" (ID: {todo_id})')
        except TodoNotFoundError as e:
            print(f"Error: {e}")

    def _cmd_help(self) -> None:
        """Display help message."""
        print("\n=== Todo Application ===")
        print("1. Add todo              - Create a new task")
        print("2. View all todos        - List all your tasks")
        print("3. Mark todo as complete - Mark a task as done")
        print("4. Mark todo as incomplete - Mark a task as not done")
        print("5. Update todo           - Change a task's description")
        print("6. Delete todo           - Remove a task")
        print("7. Help                  - Show this message")
        print("8. Exit                  - Close the application")

    def _cmd_exit(self) -> None:
        """Exit the application."""
        self._running = False
        print("Goodbye! Have a productive day!")

    def _get_todo_id(self, prompt: str) -> Optional[int]:
        """Get a valid todo ID from the user.

        Args:
            prompt: The prompt to display.

        Returns:
            The todo ID, or None if invalid.
        """
        input_str = self._get_input(prompt).strip()
        if not input_str:
            return None
        try:
            todo_id = int(input_str)
            if todo_id < 1:
                print("Error: Invalid ID. Please enter a positive number.")
                return None
            return todo_id
        except ValueError:
            print("Error: Invalid ID. Please enter a number.")
            return None


def main() -> None:
    """Entry point for the Todo CLI application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
