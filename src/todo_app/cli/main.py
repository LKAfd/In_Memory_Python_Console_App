"""
Main CLI module for the Todo Application
"""
import argparse
import sys
import json
import socket
import os
import tempfile
import subprocess
import time
from typing import Dict, Any


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the todo CLI"""
    parser = argparse.ArgumentParser(
        prog='todo',
        description='A simple CLI todo application',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  todo add "Buy groceries"
  todo list
  todo update 1 "Buy groceries and cook dinner"
  todo complete 1
  todo delete 1
        """.strip()
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new todo item')
    add_parser.add_argument('title', nargs='+', help='Title of the todo item')

    # List command
    subparsers.add_parser('list', help='List all todo items')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a todo item')
    update_parser.add_argument('id', type=int, help='ID of the todo item to update')
    update_parser.add_argument('title', nargs='+', help='New title of the todo item')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a todo item')
    delete_parser.add_argument('id', type=int, help='ID of the todo item to delete')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark a todo item as complete')
    complete_parser.add_argument('id', type=int, help='ID of the todo item to complete')

    return parser


def get_server_port() -> int:
    """Get the port for the server"""
    return 9876  # Fixed port for the todo server


def get_server_pid_file() -> str:
    """Get the path for the server PID file"""
    temp_dir = tempfile.gettempdir()
    return os.path.join(temp_dir, 'todo_app_server.pid')


def start_server_if_needed():
    """Start the server if it's not already running"""
    server_port = get_server_port()
    server_host = 'localhost'

    # Check if server is already running by trying to connect
    try:
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.settimeout(1)  # 1 second timeout
        result = test_socket.connect_ex((server_host, server_port))
        test_socket.close()

        if result == 0:  # Connection successful
            # Server is already running
            return True
    except Exception:
        # Server is not running
        pass

    # Start the server in the background
    server_module_path = os.path.join(os.path.dirname(__file__), 'server.py')
    subprocess.Popen([sys.executable, server_module_path])

    # Wait a moment for server to start
    time.sleep(0.5)

    # Verify server started
    for _ in range(10):  # Try for up to 1 second
        try:
            test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            test_socket.settimeout(1)  # 1 second timeout
            result = test_socket.connect_ex((server_host, server_port))
            test_socket.close()

            if result == 0:  # Connection successful
                return True
        except Exception:
            time.sleep(0.1)
            continue

    return False


def send_command_to_server(command_data: Dict[str, Any]) -> str:
    """Send a command to the server and get the response"""
    server_port = get_server_port()
    server_host = 'localhost'

    # Create a TCP socket client
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((server_host, server_port))

        # Send the command as JSON
        command_json = json.dumps(command_data)
        client_socket.sendall(command_json.encode('utf-8'))

        # Receive the response
        response_data = b""
        while True:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            response_data += chunk

        return response_data.decode('utf-8').strip()

    except ConnectionRefusedError:
        return "Error: Server is not running. Please start the server first."
    except Exception as e:
        return f"Error: {e}"
    finally:
        client_socket.close()


def main():
    """Main entry point for the CLI application - direct implementation without server"""
    # Create the file-based store and services directly to maintain state across CLI invocations
    from ..storage.file_store import FileStore
    from ..core.services import TodoService
    from .commands import TodoCommands

    store = FileStore()
    service = TodoService(store)
    commands = TodoCommands(service)

    parser = create_parser()
    args = parser.parse_args()

    # Handle no command provided
    if not args.command:
        parser.print_help()
        return 0

    # Join title parts with spaces
    if hasattr(args, 'title') and isinstance(args.title, list):
        args.title = ' '.join(args.title)

    # Execute the command directly using the command handlers
    try:
        if args.command == 'add':
            result = commands.add(args.title)
        elif args.command == 'list':
            result = commands.list()
        elif args.command == 'update':
            result = commands.update(args.id, args.title)
        elif args.command == 'delete':
            result = commands.delete(args.id)
        elif args.command == 'complete':
            result = commands.complete(args.id)
        else:
            result = f"Error: Unknown command '{args.command}'. Available commands: add, list, update, delete, complete"

        print(result)
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())