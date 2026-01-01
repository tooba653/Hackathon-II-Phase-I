---

description: "Task list template for feature implementation"
---

# Tasks: In-Memory Python Console Todo App

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/cli-commands.md

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- All paths assume single project structure per plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/models/, src/services/, src/cli/
- [x] T002 Initialize pyproject.toml with Python 3.13+, no external dependencies
- [x] T003 Create src/__init__.py as empty package marker

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create TodoNotFoundError exception in src/services/todo_service.py
- [x] T005 [P] Create Todo dataclass in src/models/todo.py with id, title, completed, created_at fields
- [x] T006 Implement TodoService class with in-memory list storage and next_id counter in src/services/todo_service.py
- [x] T007 Implement add() method in TodoService (FR-001, FR-002, FR-010)
- [x] T008 Implement list_all() method in TodoService (FR-004)
- [x] T009 Implement get() method in TodoService (FR-009)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo (Priority: P1) 🎯 MVP

**Goal**: Users can add new todos with unique IDs and default incomplete status

**Independent Test**: Run add command, verify todo appears in list with ID and incomplete status

- [x] T010 [P] [US1] Implement add() validation in TodoService for empty titles (FR-010)
- [x] T011 [US1] Create CLI input handler for todo title in src/cli/todo_cli.py
- [x] T012 [US1] Create CLI output formatter for success message in src/cli/todo_cli.py
- [x] T013 [US1] Connect CLI add command to TodoService.add() in src/cli/todo_cli.py
- [x] T014 [US1] Display main menu and handle user input in src/cli/todo_cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Todos (Priority: P1)

**Goal**: Users can see all todos with their IDs, titles, and completion status

**Independent Test**: Add todos, run view command, verify all todos display correctly

- [x] T015 [P] [US2] Implement list formatting for CLI display in src/cli/todo_cli.py
- [x] T016 [P] [US2] Implement empty list message in src/cli/todo_cli.py
- [x] T017 [US2] Connect CLI view command to TodoService.list_all() in src/cli/todo_cli.py

**Checkpoint**: User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle todo completion status

**Independent Test**: Add todo, mark complete, verify status; mark incomplete, verify status

- [x] T018 [P] [US3] Implement mark_complete() method in TodoService (FR-005)
- [x] T019 [P] [US3] Implement mark_incomplete() method in TodoService (FR-006)
- [x] T020 [P] [US3] Add already-completed/incomplete validation in service methods
- [x] T021 [US3] Create CLI input handler for todo ID in src/cli/todo_cli.py
- [x] T022 [US3] Create CLI output formatters for status change messages in src/cli/todo_cli.py
- [x] T023 [US3] Connect CLI mark commands to TodoService methods in src/cli/todo_cli.py

**Checkpoint**: User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Todo (Priority: P2)

**Goal**: Users can edit todo titles

**Independent Test**: Add todo, update title, verify new title displays

- [x] T024 [P] [US4] Implement update() method in TodoService (FR-007)
- [x] T025 [P] [US4] Add title validation in update() (FR-010)
- [x] T026 [US4] Create CLI input handlers for ID and new title in src/cli/todo_cli.py
- [x] T027 [US4] Create CLI output formatter for update confirmation in src/cli/todo_cli.py
- [x] T028 [US4] Connect CLI update command to TodoService.update() in src/cli/todo_cli.py

**Checkpoint**: All P1 stories complete, P2 story ready for testing

---

## Phase 7: User Story 5 - Delete Todo (Priority: P2)

**Goal**: Users can remove todos from the list

**Independent Test**: Add todos, delete one, verify it no longer appears

- [x] T029 [P] [US5] Implement delete() method in TodoService (FR-008)
- [x] T030 [US5] Create CLI input handler for todo ID in src/cli/todo_cli.py
- [x] T031 [US5] Create CLI output formatter for delete confirmation in src/cli/todo_cli.py
- [x] T032 [US5] Connect CLI delete command to TodoService.delete() in src/cli/todo_cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T033 [P] Add error handling and user-friendly messages for all operations (FR-011)
- [x] T034 [P] Implement help command showing all menu options (FR-012)
- [x] T035 [P] Add Ctrl+C graceful handling
- [x] T036 [P] Add exit command with goodbye message
- [x] T037 [P] Add proper module docstrings and inline comments
- [x] T038 [P] Create README.md with usage instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2)
- **Polish (Phase 8)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - Can test independently
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - Can test independently
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - Can test independently
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - Can test independently

### Within Each User Story

- Core service methods BEFORE CLI integration
- CLI handlers after service methods complete
- Story complete before moving to next priority
- Parallel tasks marked with [P] can run concurrently

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel
- All service methods for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# These tasks can run in parallel:
Task T010: Implement add() validation
Task T011: Create CLI input handler
Task T012: Create CLI output formatter
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Polish phase → Final deployment
8. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Summary

| Metric | Value |
|--------|-------|
| Total Tasks | 38 |
| Parallel Tasks | 14 |
| Setup Tasks | 3 |
| Foundational Tasks | 6 |
| User Story 1 Tasks | 5 |
| User Story 2 Tasks | 3 |
| User Story 3 Tasks | 6 |
| User Story 4 Tasks | 5 |
| User Story 5 Tasks | 4 |
| Polish Tasks | 6 |

**MVP Scope**: User Story 1 (add todos) - completes after Phase 3

**Recommended First Deployment**: After User Story 1 is complete and tested

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tasks fail before implementing (if using TDD)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
