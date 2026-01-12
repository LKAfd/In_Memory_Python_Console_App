"""
Integration tests for CLI commands
"""
import unittest
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.services import TodoService
from src.todo_app.cli.commands import TodoCommands


class TestCliCommands(unittest.TestCase):
    """Integration tests for CLI command handlers"""

    def setUp(self):
        """Set up test fixtures"""
        self.store = MemoryStore()
        self.service = TodoService(self.store)
        self.commands = TodoCommands(self.service)

    def test_add_and_list_commands(self):
        """Test add and list commands work together"""
        # Add an item
        add_result = self.commands.add("Test item")
        self.assertEqual(add_result, "Added todo #1: Test item")

        # List items
        list_result = self.commands.list()
        self.assertIn("1. [ ] Test item", list_result)

        # Add another item
        add_result2 = self.commands.add("Second item")
        self.assertEqual(add_result2, "Added todo #2: Second item")

        # List all items
        list_result2 = self.commands.list()
        self.assertIn("1. [ ] Test item", list_result2)
        self.assertIn("2. [ ] Second item", list_result2)

    def test_update_command(self):
        """Test update command functionality"""
        # Add an item
        self.commands.add("Original title")

        # Update the item
        update_result = self.commands.update(1, "Updated title")
        self.assertEqual(update_result, "Updated todo #1 to: Updated title")

        # Verify the update by listing
        list_result = self.commands.list()
        self.assertIn("1. [ ] Updated title", list_result)
        self.assertNotIn("Original title", list_result)

    def test_delete_command(self):
        """Test delete command functionality"""
        # Add items
        self.commands.add("First item")
        self.commands.add("Second item")

        # Delete an item
        delete_result = self.commands.delete(1)
        self.assertEqual(delete_result, "Deleted todo #1")

        # Verify deletion by listing
        list_result = self.commands.list()
        self.assertNotIn("1. [ ] First item", list_result)
        self.assertIn("2. [ ] Second item", list_result)

    def test_complete_command(self):
        """Test complete command functionality"""
        # Add an item
        self.commands.add("Test item")

        # Complete the item
        complete_result = self.commands.complete(1)
        self.assertEqual(complete_result, "Completed todo #1")

        # Verify completion by listing
        list_result = self.commands.list()
        self.assertIn("1. [x] Test item", list_result)

    def test_error_handling(self):
        """Test error handling for invalid operations"""
        # Try to update non-existent item
        with self.assertRaises(ValueError) as context:
            self.commands.update(999, "New title")
        self.assertIn("does not exist", str(context.exception))

        # Try to delete non-existent item
        with self.assertRaises(ValueError) as context:
            self.commands.delete(999)
        self.assertIn("does not exist", str(context.exception))

        # Try to complete non-existent item
        with self.assertRaises(ValueError) as context:
            self.commands.complete(999)
        self.assertIn("does not exist", str(context.exception))

        # Try to add empty title
        with self.assertRaises(ValueError) as context:
            self.commands.add("")
        self.assertIn("cannot be empty", str(context.exception))

        # Try to update with empty title
        self.commands.add("Test item")
        with self.assertRaises(ValueError) as context:
            self.commands.update(1, "")
        self.assertIn("cannot be empty", str(context.exception))


if __name__ == '__main__':
    unittest.main()