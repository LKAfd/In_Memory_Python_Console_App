# Quickstart Guide: Phase I – In-Memory Console Todo App

## Installation

This is a Python application using only standard library components. To run:

```bash
# Clone or download the repository
# Navigate to the project directory
python -m src.todo_app
```

Or make the script executable:
```bash
chmod +x src/todo
./src/todo
```

## Usage Examples

### Adding Todo Items
```bash
# Add a new todo item
python -m src.todo_app add "Buy groceries"

# Add another item
python -m src.todo_app add "Walk the dog"
```

### Viewing Todo Items
```bash
# List all todo items
python -m src.todo_app list
```

### Updating Todo Items
```bash
# Update an existing item (assuming it has ID 1)
python -m src.todo_app update 1 "Buy groceries and cook dinner"
```

### Marking Items as Complete
```bash
# Mark an item as complete (assuming it has ID 1)
python -m src.todo_app complete 1
```

### Deleting Todo Items
```bash
# Delete an item (assuming it has ID 1)
python -m src.todo_app delete 1
```

## Sample Session

```
$ python -m src.todo_app add "Learn Python"
Added todo #1: Learn Python

$ python -m src.todo_app add "Build CLI app"
Added todo #2: Build CLI app

$ python -m src.todo_app list
1. [ ] Learn Python (created at 2026-01-09 07:30:00)
2. [ ] Build CLI app (created at 2026-01-09 07:30:05)

$ python -m src.todo_app complete 1
Completed todo #1

$ python -m src.todo_app list
1. [x] Learn Python (created at 2026-01-09 07:30:00)
2. [ ] Build CLI app (created at 2026-01-09 07:30:05)

$ python -m src.todo_app delete 2
Deleted todo #2

$ python -m src.todo_app list
1. [x] Learn Python (created at 2026-01-09 07:30:00)
```

## Error Handling

The application handles errors gracefully:

```
$ python -m src.todo_app update 999 "Invalid ID"
Error: Todo item with ID 999 does not exist

$ python -m src.todo_app add ""
Error: Title cannot be empty
```

## Architecture Overview

The application follows a clean architecture pattern:

- **CLI Layer**: Handles command parsing and user interaction
- **Core Logic**: Implements business rules and domain logic
- **Storage Layer**: Manages in-memory state only