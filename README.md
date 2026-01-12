"# In_Memory_Python_Console_App"

# Hackathon II – The Evolution of Todo (Phase I)

## Overview

This project is **Phase I** of _Hackathon II – The Evolution of Todo_, implemented as an
**in-memory Python console (CLI) Todo application**.

The project follows **AI-native, spec-driven development**:

- Human defines specifications
- Claude Code generates all implementation
- No manual coding
- Bugs are fixed by refining specs, not patching code

---

## Phase I Scope

**Objective:**  
Build a basic-level Todo application that runs entirely in memory and is operated
through command-line commands.

**Key characteristics:**

- Python console application (CLI)
- In-memory state only (no files, no database)
- Deterministic behavior
- Single-user, local execution

---

## Features (Phase I – Basic Level)

- Add a todo item
- View all todo items
- Update a todo item
- Mark a todo item as complete
- Delete a todo item

---

## Technology Stack

- Python **3.13+**
- UV (Python environment/runtime)
- Standard library only
- Claude Code + Spec-Kit Plus (specification-driven generation)

---

## How to Run

Run the Todo CLI using the following command:

````bash
C:\my_projects\hackathon_02\todo

```bash
todo add "Buy groceries"
todo list
todo update 1 "Buy groceries and cook dinner"
todo complete 1
todo delete 1
````
