"""
Unit tests for TodoItem model
"""
import unittest
from datetime import datetime
from src.todo_app.core.models import TodoItem


class TestTodoItem(unittest.TestCase):
    """Unit tests for TodoItem model"""

    def test_create_todo_item(self):
        """Test creating a TodoItem with valid data"""
        item = TodoItem(id=1, title="Test title", description="Test description", completed=False)

        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test title")
        self.assertEqual(item.description, "Test description")
        self.assertEqual(item.completed, False)
        self.assertIsInstance(item.created_at, datetime)

    def test_create_todo_item_defaults(self):
        """Test creating a TodoItem with minimal data"""
        item = TodoItem(id=1, title="Test title")

        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test title")
        self.assertEqual(item.description, "")
        self.assertEqual(item.completed, False)
        self.assertIsInstance(item.created_at, datetime)

    def test_create_todo_item_with_completion(self):
        """Test creating a TodoItem with completed=True"""
        item = TodoItem(id=1, title="Test title", completed=True)

        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test title")
        self.assertEqual(item.completed, True)

    def test_invalid_id(self):
        """Test creating a TodoItem with invalid ID raises ValueError"""
        with self.assertRaises(ValueError):
            TodoItem(id=0, title="Test title")

        with self.assertRaises(ValueError):
            TodoItem(id=-1, title="Test title")

        with self.assertRaises(ValueError):
            TodoItem(id="invalid", title="Test title")

    def test_invalid_title(self):
        """Test creating a TodoItem with invalid title raises ValueError"""
        with self.assertRaises(ValueError):
            TodoItem(id=1, title="")

        with self.assertRaises(ValueError):
            TodoItem(id=1, title="   ")  # whitespace only

        with self.assertRaises(ValueError):
            TodoItem(id=1, title=123)  # non-string

    def test_invalid_completed(self):
        """Test creating a TodoItem with invalid completed value raises ValueError"""
        with self.assertRaises(ValueError):
            TodoItem(id=1, title="Test title", completed="invalid")

    def test_title_setter_validation(self):
        """Test that setting an invalid title raises ValueError"""
        item = TodoItem(id=1, title="Test title")

        with self.assertRaises(ValueError):
            item.title = ""

        with self.assertRaises(ValueError):
            item.title = "   "  # whitespace only

    def test_completed_setter_validation(self):
        """Test that setting an invalid completed value raises ValueError"""
        item = TodoItem(id=1, title="Test title")

        with self.assertRaises(ValueError):
            item.completed = "invalid"

    def test_description_setter(self):
        """Test that description can be set to different values"""
        item = TodoItem(id=1, title="Test title")

        item.description = "New description"
        self.assertEqual(item.description, "New description")

        item.description = ""
        self.assertEqual(item.description, "")

    def test_str_representation(self):
        """Test string representation of TodoItem"""
        item = TodoItem(id=1, title="Test title", completed=False)
        expected = f"1. [ ] Test title (created at {item.created_at.strftime('%Y-%m-%d %H:%M:%S')})"
        self.assertEqual(str(item), expected)

        item.completed = True
        expected = f"1. [x] Test title (created at {item.created_at.strftime('%Y-%m-%d %H:%M:%S')})"
        self.assertEqual(str(item), expected)

    def test_repr_representation(self):
        """Test detailed string representation of TodoItem"""
        item = TodoItem(id=1, title="Test title", description="Test description", completed=True)
        expected = "TodoItem(id=1, title='Test title', description='Test description', completed=True)"
        self.assertEqual(repr(item), expected)

    def test_to_dict(self):
        """Test converting TodoItem to dictionary"""
        item = TodoItem(id=1, title="Test title", description="Test description", completed=True)
        data = item.to_dict()

        self.assertEqual(data["id"], 1)
        self.assertEqual(data["title"], "Test title")
        self.assertEqual(data["description"], "Test description")
        self.assertEqual(data["completed"], True)
        self.assertEqual(data["created_at"], item.created_at.isoformat())

    def test_from_dict(self):
        """Test creating TodoItem from dictionary"""
        original_item = TodoItem(id=1, title="Test title", description="Test description", completed=True)
        data = original_item.to_dict()

        item = TodoItem.from_dict(data)

        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test title")
        self.assertEqual(item.description, "Test description")
        self.assertEqual(item.completed, True)
        self.assertEqual(item.created_at, original_item.created_at)


if __name__ == '__main__':
    unittest.main()