"""
Contract tests for CLI command interfaces
"""
import unittest
from src.todo_app.cli.main import create_parser


class TestCommandContracts(unittest.TestCase):
    """Contract tests for CLI command interfaces"""

    def test_add_command_contract(self):
        """Test the add command follows the specified contract"""
        parser = create_parser()

        # Parse add command with a title
        args = parser.parse_args(['add', 'Test', 'title'])
        self.assertEqual(args.command, 'add')
        self.assertEqual(args.title, ['Test', 'title'])

    def test_list_command_contract(self):
        """Test the list command follows the specified contract"""
        parser = create_parser()

        # Parse list command
        args = parser.parse_args(['list'])
        self.assertEqual(args.command, 'list')

    def test_update_command_contract(self):
        """Test the update command follows the specified contract"""
        parser = create_parser()

        # Parse update command with ID and new title
        args = parser.parse_args(['update', '1', 'New', 'title'])
        self.assertEqual(args.command, 'update')
        self.assertEqual(args.id, 1)
        self.assertEqual(args.title, ['New', 'title'])

    def test_delete_command_contract(self):
        """Test the delete command follows the specified contract"""
        parser = create_parser()

        # Parse delete command with ID
        args = parser.parse_args(['delete', '1'])
        self.assertEqual(args.command, 'delete')
        self.assertEqual(args.id, 1)

    def test_complete_command_contract(self):
        """Test the complete command follows the specified contract"""
        parser = create_parser()

        # Parse complete command with ID
        args = parser.parse_args(['complete', '1'])
        self.assertEqual(args.command, 'complete')
        self.assertEqual(args.id, 1)


if __name__ == '__main__':
    unittest.main()