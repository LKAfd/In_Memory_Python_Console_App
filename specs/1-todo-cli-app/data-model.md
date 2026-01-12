# Data Model: Phase I – In-Memory Console Todo App

## Entities

### TodoItem
Represents a single task in the todo list

**Fields:**
- `id`: int - Sequential numeric identifier starting from 1
- `title`: str - Title or description of the todo item
- `description`: str - Optional detailed description (can be empty string)
- `completed`: bool - Whether the item has been completed (default: False)
- `created_at`: datetime - Timestamp when the item was created

**Validation Rules:**
- `id` must be a positive integer
- `title` must be non-empty string (after stripping whitespace)
- `completed` must be boolean
- `created_at` must be a valid datetime object

**State Transitions:**
- Initially: `completed = False`
- On completion: `completed` changes from `False` to `True`
- Cannot transition back from `True` to `False` (completion is permanent in this implementation)

## Collections

### TodoList
An in-memory collection of TodoItem objects

**Operations:**
- Add: Creates new TodoItem with next available ID
- Get: Retrieve TodoItem by ID
- Update: Modify existing TodoItem properties
- Delete: Remove TodoItem by ID
- List: Retrieve all TodoItems
- Complete: Mark TodoItem as completed by ID

**Constraints:**
- IDs must be unique within the collection
- IDs must be sequential starting from 1
- Deleted IDs are not reused (next ID continues sequence)