# Research: Phase I – In-Memory Console Todo App

## Decision: CLI Framework Selection
**Rationale**: For Phase I, we must use only Python standard library components. The built-in `argparse` module provides robust command-line argument parsing capabilities without external dependencies. It supports subcommands (add, view, update, delete, complete), argument validation, and help generation.

**Alternatives considered**:
- Click: Popular but requires external dependency
- Typer: Modern but requires external dependency
- Plain sys.argv: Possible but lacks built-in validation and help

## Decision: Memory Store Implementation
**Rationale**: Python's built-in `list` and `dict` data structures provide efficient in-memory storage with O(1) lookup for indexed access. We'll use a list to store TodoItem objects with numeric indices for IDs, allowing for sequential ID assignment starting from 1.

**Alternatives considered**:
- SQLite in-memory: Would work but violates "standard library only" constraint
- Custom data structures: Unnecessary complexity for basic functionality

## Decision: Date/Time Handling
**Rationale**: Python's built-in `datetime` module provides reliable timestamp functionality for tracking when todo items are created. Using `datetime.now()` gives us the required timestamp for the createdAt property in the TodoItem entity.

**Alternatives considered**:
- time module: Lower precision than datetime
- Manual string formatting: Error-prone and less reliable

## Decision: Error Handling Approach
**Rationale**: Following Python conventions, we'll use exceptions for error conditions (like invalid IDs) and catch them at the CLI boundary to display user-friendly error messages. This ensures graceful handling without application crashes.

**Alternatives considered**:
- Return codes: Less Pythonic and harder to manage
- Special return values: Could be ignored by callers

## Decision: Command Structure
**Rationale**: Using argparse subcommands with a structure like `todo add "item"`, `todo list`, `todo update 1 "new title"`, etc., provides clear, intuitive CLI usage that matches common Unix command patterns.

**Alternatives considered**:
- Positional arguments only: Less flexible and clear
- Configuration files: Overkill for simple CLI app