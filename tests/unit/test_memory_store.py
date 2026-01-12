"""
Unit tests for MemoryStore
"""
import unittest
from src.todo_app.storage.memory_store import MemoryStore
from src.todo_app.core.models import TodoItem


class TestMemoryStore(unittest.TestCase):
    """Unit tests for MemoryStore"""

    def setUp(self):
        """Set up test fixtures"""
        self.store = MemoryStore()

    def test_add_item(self):
        """Test adding an item to the store"""
        item = self.store.add_item("Test title", "Test description")

        self.assertIsInstance(item, TodoItem)
        self.assertEqual(item.id, 1)
        self.assertEqual(item.title, "Test title")
        self.assertEqual(item.description, "Test description")
        self.assertEqual(item.completed, False)

        # Verify item can be retrieved
        retrieved = self.store.get_item(1)
        self.assertEqual(retrieved.id, item.id)
        self.assertEqual(retrieved.title, item.title)

    def test_get_item(self):
        """Test retrieving an item from the store"""
        # Add an item
        added_item = self.store.add_item("Test title")

        # Retrieve the item
        retrieved = self.store.get_item(1)
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.id, 1)
        self.assertEqual(retrieved.title, "Test title")

        # Try to retrieve a non-existent item
        non_existent = self.store.get_item(999)
        self.assertIsNone(non_existent)

    def test_update_item(self):
        """Test updating an item in the store"""
        # Add an item
        original = self.store.add_item("Original title", "Original description")

        # Update the item
        updated = self.store.update_item(1, "Updated title", "Updated description")

        self.assertIsNotNone(updated)
        self.assertEqual(updated.id, 1)
        self.assertEqual(updated.title, "Updated title")
        self.assertEqual(updated.description, "Updated description")

        # Verify the update persisted
        retrieved = self.store.get_item(1)
        self.assertEqual(retrieved.title, "Updated title")
        self.assertEqual(retrieved.description, "Updated description")

    def test_update_item_partial(self):
        """Test updating only title or description"""
        # Add an item
        original = self.store.add_item("Original title", "Original description")

        # Update only the title
        updated = self.store.update_item(1, title="Updated title")

        self.assertIsNotNone(updated)
        self.assertEqual(updated.title, "Updated title")
        self.assertEqual(updated.description, "Original description")  # Should remain unchanged

        # Update only the description
        updated2 = self.store.update_item(1, description="New description")

        self.assertIsNotNone(updated2)
        self.assertEqual(updated2.title, "Updated title")  # Should remain unchanged
        self.assertEqual(updated2.description, "New description")

    def test_update_nonexistent_item(self):
        """Test updating a non-existent item returns None"""
        result = self.store.update_item(999, "New title")
        self.assertIsNone(result)

    def test_delete_item(self):
        """Test deleting an item from the store"""
        # Add an item
        self.store.add_item("Test title")

        # Verify it exists
        self.assertIsNotNone(self.store.get_item(1))

        # Delete the item
        result = self.store.delete_item(1)
        self.assertTrue(result)

        # Verify it's gone
        self.assertIsNone(self.store.get_item(1))

        # Try to delete a non-existent item
        result = self.store.delete_item(999)
        self.assertFalse(result)

    def test_list_items(self):
        """Test listing all items in the store"""
        # Add some items
        item1 = self.store.add_item("First item")
        item2 = self.store.add_item("Second item")
        item3 = self.store.add_item("Third item")

        # List all items
        items = self.store.list_items()

        self.assertEqual(len(items), 3)
        self.assertEqual(items[0].id, 1)
        self.assertEqual(items[1].id, 2)
        self.assertEqual(items[2].id, 3)

        # Verify they're sorted by ID
        self.assertEqual([item.id for item in items], [1, 2, 3])

    def test_empty_list(self):
        """Test listing items when store is empty"""
        items = self.store.list_items()
        self.assertEqual(len(items), 0)
        self.assertEqual(items, [])

    def test_complete_item(self):
        """Test marking an item as complete"""
        # Add an item
        item = self.store.add_item("Test title")

        # Verify it starts as incomplete
        self.assertFalse(item.completed)

        # Mark as complete
        completed = self.store.complete_item(1)

        self.assertIsNotNone(completed)
        self.assertTrue(completed.completed)

        # Verify the change persisted
        retrieved = self.store.get_item(1)
        self.assertTrue(retrieved.completed)

    def test_complete_nonexistent_item(self):
        """Test completing a non-existent item returns None"""
        result = self.store.complete_item(999)
        self.assertIsNone(result)

    def test_sequential_ids(self):
        """Test that IDs are assigned sequentially"""
        item1 = self.store.add_item("First")
        item2 = self.store.add_item("Second")
        item3 = self.store.add_item("Third")

        self.assertEqual(item1.id, 1)
        self.assertEqual(item2.id, 2)
        self.assertEqual(item3.id, 3)

    def test_id_reuse_after_deletion(self):
        """Test that IDs are not reused after deletion"""
        # Add items
        item1 = self.store.add_item("First")
        item2 = self.store.add_item("Second")
        item3 = self.store.add_item("Third")

        # Delete middle item
        self.store.delete_item(2)

        # Add new item - should get ID 4, not reuse ID 2
        item4 = self.store.add_item("Fourth")

        self.assertEqual(item4.id, 4)

    def test_clear_all(self):
        """Test clearing all items from the store"""
        # Add some items
        self.store.add_item("First")
        self.store.add_item("Second")

        # Verify they exist
        self.assertEqual(len(self.store.list_items()), 2)

        # Clear all
        self.store.clear_all()

        # Verify store is empty
        self.assertEqual(len(self.store.list_items()), 0)

        # Next added item should have ID 1
        new_item = self.store.add_item("New first")
        self.assertEqual(new_item.id, 1)


if __name__ == '__main__':
    unittest.main()