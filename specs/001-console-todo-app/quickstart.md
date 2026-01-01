# Quickstart: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-01-01

## Prerequisites

- Python 3.13 or higher
- UV (Python package manager)

## Setup

1. **Clone the repository** (if not already done):
   ```bash
   git clone <repository-url>
   cd Todo-App
   ```

2. **Install dependencies** (no external dependencies required):
   ```bash
   uv sync
   ```

   This creates a virtual environment with Python 3.13+.

3. **Activate the virtual environment**:
   ```bash
   source .venv/bin/activate  # Linux/macOS
   # or
   .venv\Scripts\activate     # Windows
   ```

   Or run with UV directly:
   ```bash
   uv run python -m todo_cli
   ```

## Running the Application

From the repository root:

```bash
uv run python -m src.cli.todo_cli
```

Or if the package is installed:

```bash
python -m src.cli.todo_cli
```

## First-Time Usage

1. Run the application:
   ```bash
   uv run python -m src.cli.todo_cli
   ```

2. You should see the main menu:
   ```
   === Todo Application ===
   1. Add todo
   2. View all todos
   3. Mark todo as complete
   4. Mark todo as incomplete
   5. Update todo
   6. Delete todo
   7. Help
   8. Exit

   Enter your choice (1-8):
   ```

3. Try adding your first todo:
   - Enter `1` and press Enter
   - Enter a title like "Learn Python"
   - Press Enter

4. View your todos:
   - Enter `2` to see the list

5. Explore other commands using the menu numbers.

## Example Session

```
$ uv run python -m src.cli.todo_cli

=== Todo Application ===
1. Add todo
2. View all todos
3. Mark todo as complete
4. Mark todo as incomplete
5. Update todo
6. Delete todo
7. Help
8. Exit

Enter your choice (1-8): 1
Enter todo title: Learn Python
✓ Todo added: "Learn Python" (ID: 1)

Enter your choice (1-8): 1
Enter todo title: Build a todo app
✓ Todo added: "Build a todo app" (ID: 2)

Enter your choice (1-8): 2
=== Your Todos ===
[1] ○ Learn Python
[2] ○ Build a todo app

2 todos (2 incomplete, 0 complete)

Enter your choice (1-8): 3
Enter todo ID to mark complete: 1
✓ Todo marked as complete: "Learn Python" (ID: 1)

Enter your choice (1-8): 2
=== Your Todos ===
[1] ✓ Learn Python
[2] ○ Build a todo app

2 todos (1 incomplete, 1 complete)

Enter your choice (1-8): 8
Goodbye! Have a productive day!
```

## Troubleshooting

### "Python 3.13 not found"

Install Python 3.13 from [python.org](https://www.python.org/downloads/) or via pyenv:

```bash
# macOS with Homebrew
brew install python@3.13

# Linux (Ubuntu)
sudo apt install python3.13 python3.13-venv python3.13-dev
```

### "UV not found"

Install UV:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Module not found errors

Ensure you're running from the repository root and the virtual environment is activated:

```bash
cd Todo-App
uv run python -m src.cli.todo_cli
```

## Next Steps

After verifying the application works:
1. Review `plan.md` for the implementation architecture
2. Review `data-model.md` for the Todo entity design
3. Review `contracts/cli-commands.md` for command specifications
4. Run `/sp.tasks` to generate implementation tasks
