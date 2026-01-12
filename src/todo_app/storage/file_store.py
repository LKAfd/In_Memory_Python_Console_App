"""
File-based storage implementation for the Todo CLI Application
This maintains state across CLI invocations by storing data in a JSON file
"""
import json
import os
from typing import Dict, List, Optional
from ..core.models import TodoItem


class FileStore:
    """
    File-based storage for Todo items that persists across CLI invocations
    """

    def __init__(self, file_path: str = None):
        """
        Initialize the file store

        Args:
            file_path: Path to the JSON file to store data. If None, uses default location
        """
        if file_path is None:
            # Use a file in the user's temp directory to persist data across runs
            import tempfile
            file_path = os.path.join(tempfile.gettempdir(), 'todo_app_data.json')

        self.file_path = file_path
        self._store: Dict[int, TodoItem] = {}
        self._next_id = 1
        self.load_from_file()

    def load_from_file(self):
        """Load data from the JSON file"""
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                # Reconstruct TodoItems from the stored data
                for item_data in data.get('items', []):
                    item = TodoItem.from_dict(item_data)
                    self._store[item.id] = item

                self._next_id = data.get('next_id', 1)

                # Ensure next_id is greater than any existing ID
                max_id = max([item.id for item in self._store.values()], default=0)
                self._next_id = max(self._next_id, max_id + 1)

            except (json.JSONDecodeError, KeyError, ValueError):
                # If there's an error loading the file, start fresh
                self._store = {}
                self._next_id = 1

    def save_to_file(self):
        """Save data to the JSON file"""
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

        # Convert items to dictionaries
        items_data = [item.to_dict() for item in self._store.values()]
        data = {
            'items': items_data,
            'next_id': self._next_id
        }

        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)
        except IOError:
            # If we can't save, we'll lose persistence but the app can still function
            pass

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
        self.save_to_file()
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

        self.save_to_file()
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
            self.save_to_file()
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
        self.save_to_file()
        return item

    def clear_all(self):
        """Clear all items from the store (for testing purposes)"""
        self._store.clear()
        self._next_id = 1
        self.save_to_file()