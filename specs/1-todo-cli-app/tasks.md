---
description: "Task list for Phase I In-Memory Console Todo App implementation"
---

# Tasks: Phase I – In-Memory Console Todo App

**Input**: Design documents from `/specs/1-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.
In this case, we'll include tests based on the spec's requirements for deterministic behavior and error handling.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/todo_app/
- [X] T002 Create src/todo_app/__init__.py
- [X] T003 Create src/todo_app/cli/__init__.py
- [X] T004 Create src/todo_app/core/__init__.py
- [X] T005 Create src/todo_app/storage/__init__.py
- [X] T006 Create src/__main__.py entry point
- [X] T007 Create todo executable script in project root
- [X] T008 Create tests/ directory structure

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T009 [P] Create TodoItem model in src/todo_app/core/models.py
- [X] T010 [P] Create in-memory storage implementation in src/todo_app/storage/memory_store.py
- [X] T011 [P] Create todo application service in src/todo_app/core/services.py
- [X] T012 [P] Create CLI argument parser in src/todo_app/cli/main.py
- [X] T013 Create basic error handling infrastructure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add and View Todo Items (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list and view them in a single terminal session

**Independent Test**: Can be fully tested by running the CLI, adding multiple todo items, viewing the list, and verifying all items appear correctly. Delivers the fundamental value of a todo application.

### Tests for User Story 1 (OPTIONAL - included for deterministic behavior) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T014 [P] [US1] Contract test for add command in tests/contract/test_command_contracts.py
- [X] T015 [P] [US1] Contract test for list command in tests/contract/test_command_contracts.py
- [X] T016 [P] [US1] Unit test for TodoItem model in tests/unit/test_models.py
- [X] T017 [P] [US1] Unit test for memory store in tests/unit/test_memory_store.py

### Implementation for User Story 1

- [X] T018 [P] [US1] Implement add command handler in src/todo_app/cli/commands.py
- [X] T019 [P] [US1] Implement list command handler in src/todo_app/cli/commands.py
- [X] T020 [US1] Connect CLI commands to application services (depends on T011)
- [X] T021 [US1] Implement validation for add command (non-empty title)
- [X] T022 [US1] Add success response formatting for add command
- [X] T023 [US1] Add success response formatting for list command
- [X] T024 [US1] Test User Story 1 functionality independently

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Update and Delete Todo Items (Priority: P2)

**Goal**: Enable users to modify or remove existing todo items from their list using identifiers

**Independent Test**: Can be tested by adding items, updating specific ones by ID, deleting others by ID, and verifying the changes persist in the current session.

### Tests for User Story 2 (OPTIONAL - included for deterministic behavior) ⚠️

- [X] T025 [P] [US2] Contract test for update command in tests/contract/test_command_contracts.py
- [X] T026 [P] [US2] Contract test for delete command in tests/contract/test_command_contracts.py
- [X] T027 [P] [US2] Integration test for update/delete operations in tests/integration/test_cli_commands.py

### Implementation for User Story 2

- [X] T028 [P] [US2] Implement update command handler in src/todo_app/cli/commands.py
- [X] T029 [P] [US2] Implement delete command handler in src/todo_app/cli/commands.py
- [X] T030 [US2] Add validation for update/delete commands (valid ID exists)
- [X] T031 [US2] Add success response formatting for update command
- [X] T032 [US2] Add success response formatting for delete command
- [X] T033 [US2] Add error handling for invalid IDs in update/delete operations
- [X] T034 [US2] Test User Story 2 functionality independently

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Mark Todo Items as Complete (Priority: P3)

**Goal**: Enable users to mark completed tasks as done to track progress and distinguish between pending and completed tasks

**Independent Test**: Can be tested by adding items, marking specific ones as complete by ID, and verifying the completion status is reflected when viewing the list.

### Tests for User Story 3 (OPTIONAL - included for deterministic behavior) ⚠️

- [X] T035 [P] [US3] Contract test for complete command in tests/contract/test_command_contracts.py
- [X] T036 [P] [US3] Integration test for complete operations in tests/integration/test_cli_commands.py

### Implementation for User Story 3

- [X] T037 [US3] Implement complete command handler in src/todo_app/cli/commands.py
- [X] T038 [US3] Add validation for complete command (valid ID exists)
- [X] T039 [US3] Add success response formatting for complete command
- [X] T040 [US3] Add error handling for invalid IDs in complete operations
- [X] T041 [US3] Handle duplicate completion gracefully
- [X] T042 [US3] Update list display to show completion status clearly
- [X] T043 [US3] Test User Story 3 functionality independently

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T044 [P] Add comprehensive error handling for all commands in src/todo_app/cli/main.py
- [X] T045 [P] Add validation for all user inputs across all commands
- [X] T046 [P] Add help text and usage information for all commands
- [X] T047 [P] Additional unit tests for edge cases in tests/unit/
- [X] T048 [P] Add logging for all operations
- [X] T049 [P] Run quickstart.md validation scenarios
- [X] T050 [P] Final integration testing across all features

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
- [ ] T014 [P] [US1] Contract test for add command in tests/contract/test_command_contracts.py
- [ ] T015 [P] [US1] Contract test for list command in tests/contract/test_command_contracts.py
- [ ] T016 [P] [US1] Unit test for TodoItem model in tests/unit/test_models.py
- [ ] T017 [P] [US1] Unit test for memory store in tests/unit/test_memory_store.py

# Launch all implementation for User Story 1 together:
- [ ] T018 [P] [US1] Implement add command handler in src/todo_app/cli/commands.py
- [ ] T019 [P] [US1] Implement list command handler in src/todo_app/cli/commands.py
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
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence