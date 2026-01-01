# Todo CLI Application

A simple in-memory console todo application built with Python 3.13+.

## Features

- Add new todos with unique IDs
- View all todos with completion status
- Mark todos as complete or incomplete
- Update todo titles
- Delete todos
- Help command
- Graceful exit

## Installation

```bash
# Install dependencies
uv sync

# Activate virtual environment
source .venv/bin/activate  # Linux/macOS
# or
.venv\Scripts\activate     # Windows
```

## Usage

```bash
# Run the application
python -m src.cli.todo_cli
```

Or with UV:

```bash
uv run python -m src.cli.todo_cli
```

## Example Session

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

Enter your choice (1-8): 8
Goodbye! Have a productive day!
```

## Project Structure

```
src/
├── __init__.py
├── cli/
│   ├── __init__.py
│   └── todo_cli.py      # CLI controller and menu system
├── models/
│   ├── __init__.py
│   └── todo.py          # Todo dataclass
└── services/
    ├── __init__.py
    └── todo_service.py  # Business logic for todo operations

tests/
pyproject.toml
uv.lock
.gitignore
```

## Requirements

- Python 3.13+
- No external dependencies (standard library only)

## Development

This project is part of a multi-phase todo application:

- Phase I: In-Memory Python Console App (this project)
- Phase II: Full-Stack Web Application (Next.js + FastAPI)
- Phase III: AI-Powered Todo Chatbot
- Phase IV: Local Kubernetes Deployment
- Phase V: Advanced Cloud Deployment

## License

MIT
"# Hackathon-II-Phase-I" 
