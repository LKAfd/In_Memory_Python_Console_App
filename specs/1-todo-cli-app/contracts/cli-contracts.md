# CLI Command Contracts: Phase I – In-Memory Console Todo App

## Command Interface Specifications

### Add Command
```
todo add "<title>"
```

**Input**: Title string (quoted to handle spaces)
**Output**: Confirmation message with assigned ID
**Success Response**: `"Added todo #<id>: <title>"`
**Error Response**: `"Error: <error_message>"`

**Validation**:
- Title must not be empty after trimming whitespace
- Title length must be reasonable (not exceed system limits)

### List Command
```
todo list
```

**Input**: None
**Output**: Formatted list of all todo items with IDs, titles, and completion status
**Success Response**: Multi-line output showing all items
**Error Response**: `"Error: <error_message>"`

### Update Command
```
todo update <id> "<new_title>"
```

**Input**: Numeric ID and new title string
**Output**: Confirmation message
**Success Response**: `"Updated todo #<id> to: <new_title>"`
**Error Response**: `"Error: <error_message>"`

**Validation**:
- ID must exist in the todo list
- New title must not be empty after trimming whitespace

### Delete Command
```
todo delete <id>
```

**Input**: Numeric ID
**Output**: Confirmation message
**Success Response**: `"Deleted todo #<id>"`
**Error Response**: `"Error: <error_message>"`

**Validation**:
- ID must exist in the todo list

### Complete Command
```
todo complete <id>
```

**Input**: Numeric ID
**Output**: Confirmation message
**Success Response**: `"Completed todo #<id>"`
**Error Response**: `"Error: <error_message>"`

**Validation**:
- ID must exist in the todo list

### Edge Case Contracts

#### Invalid Command
```
todo invalidcommand
```
**Output**: Error message
**Response**: `"Error: Unknown command 'invalidcommand'. Available commands: add, list, update, delete, complete"`

#### Invalid ID
```
todo update 999 "new title"
```
**Output**: Error message
**Response**: `"Error: Todo item with ID 999 does not exist"`

#### Empty Title
```
todo add ""
```
**Output**: Error message
**Response**: `"Error: Title cannot be empty"`