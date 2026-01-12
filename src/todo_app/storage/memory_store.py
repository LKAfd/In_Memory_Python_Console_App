"""
In-memory storage implementation for the Todo CLI Application
"""
from typing import Dict, List, Optional
from ..core.models import TodoItem


class MemoryStore:
    """
    In-memory storage for Todo items
    """

    def __init__(self):
        """Initialize the in-memory store"""
        self._store: Dict[int, TodoItem] = {}
        self._next_id = 1

    def _get_next_id(self) -> int:
        """Get the next available ID"""
        # According to the data model, IDs must be sequential and deleted IDs are not reused
        # So we always use the next ID in sequence
        while self._next_id in self._store:
            self._next_id += 1
        return self._next_id

    def add_item(self, title: str, description: str = "") -> TodoItem:
        """
        Add a new TodoItem to the store

        Args:
            title: Title of the todo item
            description: Optional description of the todo item

        Returns:
            The created TodoItem with assigned ID
        """
        new_id = self._get_next_id()
        item = TodoItem(id=new_id, title=title, description=description)
        self._store[new_id] = item
        # Increment next_id to avoid reusing the same ID
        self._next_id = max(self._next_id, new_id + 1)
        return item

    def get_item(self, item_id: int) -> Optional[TodoItem]:
        """
        Retrieve a TodoItem by ID

        Args:
            item_id: The ID of the item to retrieve

        Returns:
            The TodoItem if found, None otherwise
        """
        return self._store.get(item_id)

    def update_item(self, item_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[TodoItem]:
        """
        Update an existing TodoItem

        Args:
            item_id: The ID of the item to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated TodoItem if found, None otherwise
        """
        item = self.get_item(item_id)
        if item is None:
            return None

        if title is not None:
            item.title = title
        if description is not None:
            item.description = description

        return item

    def delete_item(self, item_id: int) -> bool:
        """
        Delete a TodoItem by ID

        Args:
            item_id: The ID of the item to delete

        Returns:
            True if the item was deleted, False if it didn't exist
        """
        if item_id in self._store:
            del self._store[item_id]
            # We don't need to update _next_id here since _get_next_id() will find the next available ID
            # when a new item is added
            return True
        return False

    def list_items(self) -> List[TodoItem]:
        """
        Retrieve all TodoItems

        Returns:
            List of all TodoItems, sorted by ID
        """
        return sorted(self._store.values(), key=lambda x: x.id)

    def complete_item(self, item_id: int) -> Optional[TodoItem]:
        """
        Mark a TodoItem as completed

        Args:
            item_id: The ID of the item to mark as completed

        Returns:
            The updated TodoItem if found, None otherwise
        """
        item = self.get_item(item_id)
        if item is None:
            return None

        item.completed = True
        return item

    def clear_all(self):
        """Clear all items from the store (for testing purposes)"""
        self._store.clear()
        self._next_id = 1