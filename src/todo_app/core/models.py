"""
TodoItem model for the Todo CLI Application
"""
from datetime import datetime
from typing import Optional


class TodoItem:
    """
    Represents a single task in the todo list
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a TodoItem

        Args:
            id: Sequential numeric identifier starting from 1
            title: Title or description of the todo item
            description: Optional detailed description (can be empty string)
            completed: Whether the item has been completed (default: False)
        """
        if not isinstance(id, int) or id <= 0:
            raise ValueError("ID must be a positive integer")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must be non-empty string after stripping whitespace")

        if not isinstance(completed, bool):
            raise ValueError("Completed must be boolean")

        self._id = id
        self._title = title.strip()
        self._description = description
        self._completed = completed
        self._created_at = datetime.now()

    @property
    def id(self) -> int:
        """Get the item ID"""
        return self._id

    @property
    def title(self) -> str:
        """Get the item title"""
        return self._title

    @title.setter
    def title(self, value: str):
        """Set the item title"""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Title must be non-empty string after stripping whitespace")
        self._title = value.strip()

    @property
    def description(self) -> str:
        """Get the item description"""
        return self._description

    @description.setter
    def description(self, value: str):
        """Set the item description"""
        if not isinstance(value, str):
            raise ValueError("Description must be a string")
        self._description = value

    @property
    def completed(self) -> bool:
        """Get the completion status"""
        return self._completed

    @completed.setter
    def completed(self, value: bool):
        """Set the completion status"""
        if not isinstance(value, bool):
            raise ValueError("Completed must be boolean")
        self._completed = value

    @property
    def created_at(self) -> datetime:
        """Get the creation timestamp"""
        return self._created_at

    def __str__(self) -> str:
        """String representation for display"""
        status = "x" if self.completed else " "
        return f"{self.id}. [{status}] {self.title} (created at {self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"

    def __repr__(self) -> str:
        """Detailed string representation"""
        return f"TodoItem(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def to_dict(self) -> dict:
        """Convert to dictionary representation"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Create TodoItem from dictionary representation"""
        item = cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )
        # Set the created_at if provided
        if "created_at" in data:
            from datetime import datetime
            item._created_at = datetime.fromisoformat(data["created_at"])
        return item