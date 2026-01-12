"""
Application services for the Todo CLI Application
"""
from typing import List, Optional
from ..core.models import TodoItem
from ..storage.memory_store import MemoryStore


class TodoService:
    """
    Application service layer for todo operations
    """

    def __init__(self, store: MemoryStore):
        """
        Initialize the TodoService

        Args:
            store: The storage backend to use
        """
        self.store = store

    def add_todo(self, title: str, description: str = "") -> TodoItem:
        """
        Add a new todo item

        Args:
            title: Title of the todo item
            description: Optional description of the todo item

        Returns:
            The created TodoItem

        Raises:
            ValueError: If the title is empty
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        return self.store.add_item(title=title, description=description)

    def list_todos(self) -> List[TodoItem]:
        """
        List all todo items

        Returns:
            List of all TodoItems
        """
        return self.store.list_items()

    def update_todo(self, item_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[TodoItem]:
        """
        Update a todo item

        Args:
            item_id: ID of the item to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            Updated TodoItem if found, None otherwise
        """
        # If title is provided, validate it's not empty
        if title is not None and (not title or not title.strip()):
            raise ValueError("Title cannot be empty")

        return self.store.update_item(item_id, title, description)

    def delete_todo(self, item_id: int) -> bool:
        """
        Delete a todo item

        Args:
            item_id: ID of the item to delete

        Returns:
            True if deleted, False if not found
        """
        return self.store.delete_item(item_id)

    def complete_todo(self, item_id: int) -> Optional[TodoItem]:
        """
        Mark a todo item as complete

        Args:
            item_id: ID of the item to mark as complete

        Returns:
            Updated TodoItem if found, None otherwise
        """
        return self.store.complete_item(item_id)

    def get_todo(self, item_id: int) -> Optional[TodoItem]:
        """
        Get a specific todo item

        Args:
            item_id: ID of the item to retrieve

        Returns:
            TodoItem if found, None otherwise
        """
        return self.store.get_item(item_id)