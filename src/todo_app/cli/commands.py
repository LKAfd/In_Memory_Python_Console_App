"""
Command handlers for the Todo CLI Application
"""
from typing import Optional
from ..core.services import TodoService


class TodoCommands:
    """
    Command handlers for the CLI interface
    """

    def __init__(self, service: TodoService):
        """
        Initialize the command handlers

        Args:
            service: The todo service to use
        """
        self.service = service

    def add(self, title: str) -> str:
        """
        Add a new todo item

        Args:
            title: Title of the todo item

        Returns:
            Success message with assigned ID
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        item = self.service.add_todo(title=title)
        return f"Added todo #{item.id}: {item.title}"

    def list(self) -> str:
        """
        List all todo items

        Returns:
            Formatted list of all todo items
        """
        items = self.service.list_todos()

        if not items:
            return "No todo items found."

        return "\n".join(str(item) for item in items)

    def update(self, item_id: int, new_title: str) -> str:
        """
        Update a todo item

        Args:
            item_id: ID of the item to update
            new_title: New title for the item

        Returns:
            Success message
        """
        if not new_title or not new_title.strip():
            raise ValueError("Title cannot be empty")

        item = self.service.update_todo(item_id, title=new_title)
        if item is None:
            raise ValueError(f"Todo item with ID {item_id} does not exist")

        return f"Updated todo #{item.id} to: {item.title}"

    def delete(self, item_id: int) -> str:
        """
        Delete a todo item

        Args:
            item_id: ID of the item to delete

        Returns:
            Success message
        """
        success = self.service.delete_todo(item_id)
        if not success:
            raise ValueError(f"Todo item with ID {item_id} does not exist")

        return f"Deleted todo #{item_id}"

    def complete(self, item_id: int) -> str:
        """
        Mark a todo item as complete

        Args:
            item_id: ID of the item to mark as complete

        Returns:
            Success message
        """
        item = self.service.complete_todo(item_id)
        if item is None:
            raise ValueError(f"Todo item with ID {item_id} does not exist")

        return f"Completed todo #{item.id}"