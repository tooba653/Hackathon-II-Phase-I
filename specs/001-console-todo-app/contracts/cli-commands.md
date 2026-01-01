# CLI Command Contracts: In-Memory Python Console Todo App

**Feature**: 001-console-todo-app
**Date**: 2026-01-01

## Main Menu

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

## Command Specifications

### 1. Add Todo

**Menu Option**: 1

**Input**: User enters a title when prompted

**Prompt**: "Enter todo title: "

**Validation**:
- Title must not be empty or whitespace-only
- Leading/trailing whitespace is trimmed

**Success Output**:
```
✓ Todo added: "Buy groceries" (ID: 1)
```

**Error Output**:
```
✗ Error: Todo title cannot be empty.
```

---

### 2. View All Todos

**Menu Option**: 2

**Input**: None (displays immediately)

**Output (empty list)**:
```
No todos yet. Add one to get started!
```

**Output (with todos)**:
```
=== Your Todos ===
[1] ○ Buy groceries
[2] ○ Finish report
[3] ✓ Call mom

3 todos (2 incomplete, 1 complete)
```

**Legend**:
- `[ID]` Todo number
- `○` Incomplete
- `✓` Complete

---

### 3. Mark Todo as Complete

**Menu Option**: 3

**Input**: Integer ID when prompted

**Prompt**: "Enter todo ID to mark complete: "

**Success Output**:
```
✓ Todo marked as complete: "Buy groceries" (ID: 1)
```

**Error Output (not found)**:
```
✗ Error: Todo with ID 1 not found.
```

**Error Output (already complete)**:
```
✗ Error: Todo "Buy groceries" is already complete.
```

---

### 4. Mark Todo as Incomplete

**Menu Option**: 4

**Input**: Integer ID when prompted

**Prompt**: "Enter todo ID to mark incomplete: "

**Success Output**:
```
○ Todo marked as incomplete: "Buy groceries" (ID: 1)
```

**Error Output (not found)**:
```
✗ Error: Todo with ID 1 not found.
```

**Error Output (already incomplete)**:
```
✗ Error: Todo "Buy groceries" is already incomplete.
```

---

### 5. Update Todo

**Menu Option**: 5

**Input**: Two prompts in sequence

**Prompt 1**: "Enter todo ID to update: "
**Prompt 2**: "Enter new title: "

**Success Output**:
```
✓ Todo updated: "Buy milk" → "Buy almond milk" (ID: 1)
```

**Error Output (ID not found)**:
```
✗ Error: Todo with ID 1 not found.
```

**Error Output (empty title)**:
```
✗ Error: New title cannot be empty. Todo not updated.
```

---

### 6. Delete Todo

**Menu Option**: 6

**Input**: Integer ID when prompted

**Prompt**: "Enter todo ID to delete: "

**Success Output**:
```
✓ Todo deleted: "Buy groceries" (ID: 1)
```

**Error Output (not found)**:
```
✗ Error: Todo with ID 1 not found.
```

---

### 7. Help

**Menu Option**: 7

**Output**: Shows the main menu with descriptions

```
=== Todo Application ===
1. Add todo              - Create a new task
2. View all todos        - List all your tasks
3. Mark todo as complete - Mark a task as done
4. Mark todo as incomplete - Mark a task as not done
5. Update todo           - Change a task's description
6. Delete todo           - Remove a task
7. Help                  - Show this message
8. Exit                  - Close the application

Enter your choice (1-8):
```

---

### 8. Exit

**Menu Option**: 8

**Input**: None

**Output**:
```
Goodbye! Have a productive day!
```

## Input Validation Rules

| Input Type | Validation | Error Message |
|------------|------------|---------------|
| Menu choice | Must be 1-8 integer | "Invalid choice. Please enter a number 1-8." |
| Todo ID | Must be positive integer | "Invalid ID. Please enter a positive number." |
| Todo ID | Must exist in list | "Todo with ID {id} not found." |
| Todo title | Not empty after strip | "Title cannot be empty." |

## Session Behavior

- Application starts with empty todo list
- Todos persist in memory for session duration
- Exiting clears todos (no persistence)
- Ctrl+C returns user to menu (graceful handling)
