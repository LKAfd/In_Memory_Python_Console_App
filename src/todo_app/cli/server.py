"""
Server module for the Todo Application
Implements a persistent server with in-memory storage that handles CLI commands
"""
import socket
import json
import os
import tempfile
import signal
import sys
from typing import Dict, Any
import threading
import time

# For the server to work properly when launched as a subprocess, we need to make sure
# the path is configured correctly. We'll try multiple approaches.

# Approach 1: Add the src directory to sys.path
script_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.dirname(os.path.dirname(script_dir))  # Go up two levels to src/
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

try:
    # Try importing with the adjusted path
    from src.todo_app.core.services import TodoService
    from src.todo_app.storage.memory_store import MemoryStore
    from src.todo_app.cli.commands import TodoCommands
except ImportError:
    # If that fails, try relative imports within the package
    # This approach assumes the module is run as part of the package
    sys.path.insert(0, os.path.join(src_dir, 'src'))  # Add src/src to path
    try:
        from src.todo_app.core.services import TodoService
        from src.todo_app.storage.memory_store import MemoryStore
        from src.todo_app.cli.commands import TodoCommands
    except ImportError:
        # Last resort: try importing as relative modules from the package
        sys.path.insert(0, os.getcwd())  # Add current working directory
        from src.todo_app.core.services import TodoService
        from src.todo_app.storage.memory_store import MemoryStore
        from src.todo_app.cli.commands import TodoCommands


class TodoServer:
    """
    Server class that maintains the in-memory todo store and handles client commands
    """

    def __init__(self):
        """Initialize the server with a persistent in-memory store"""
        self.store = MemoryStore()
        self.service = TodoService(self.store)
        self.commands = TodoCommands(self.service)
        self.port = self.get_port()
        self.host = 'localhost'
        self.server_socket = None
        self.running = False

    def get_port(self) -> int:
        """Get the port for the server"""
        return 9876  # Fixed port for the todo server

    def get_pid_file(self) -> str:
        """Get the path for the server PID file"""
        temp_dir = tempfile.gettempdir()
        return os.path.join(temp_dir, 'todo_app_server.pid')

    def save_pid(self):
        """Save the server PID to a file"""
        with open(self.get_pid_file(), 'w') as f:
            f.write(str(os.getpid()))

    def remove_pid_file(self):
        """Remove the PID file when server stops"""
        pid_file = self.get_pid_file()
        if os.path.exists(pid_file):
            os.remove(pid_file)

    def handle_command(self, command_data: Dict[str, Any]) -> str:
        """Handle a single command from a client"""
        command = command_data.get('command')
        args = command_data.get('args', {})

        try:
            if command == 'add':
                return self.commands.add(args['title'])
            elif command == 'list':
                return self.commands.list()
            elif command == 'update':
                return self.commands.update(args['id'], args['title'])
            elif command == 'delete':
                return self.commands.delete(args['id'])
            elif command == 'complete':
                return self.commands.complete(args['id'])
            else:
                return f"Error: Unknown command '{command}'. Available commands: add, list, update, delete, complete"
        except ValueError as e:
            return f"Error: {e}"
        except Exception as e:
            return f"Error: {e}"

    def start(self):
        """Start the server"""
        # Create TCP socket
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Allow reuse of address
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
        except OSError as e:
            print(f"Error binding to port {self.port}: {e}")
            return

        # Save PID file
        self.save_pid()

        self.running = True
        print(f"Todo server started at {self.host}:{self.port}")

        try:
            while self.running:
                try:
                    # Accept client connection
                    client_socket, _ = self.server_socket.accept()

                    # Handle client request in a separate thread to allow multiple clients
                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(client_socket,)
                    )
                    client_thread.daemon = True
                    client_thread.start()

                except socket.error:
                    if self.running:
                        continue
                    else:
                        break
        except KeyboardInterrupt:
            print("\nShutting down server...")
        finally:
            self.stop()

    def handle_client(self, client_socket):
        """Handle a single client request"""
        try:
            # Receive command data
            data = b""
            while True:
                try:
                    chunk = client_socket.recv(4096)
                    if not chunk:
                        break
                    data += chunk
                except ConnectionResetError:
                    # Client disconnected unexpectedly
                    break

            if data:
                try:
                    # Parse command
                    command_data = json.loads(data.decode('utf-8'))

                    # Process command
                    response = self.handle_command(command_data)

                    # Send response back to client
                    client_socket.sendall(response.encode('utf-8'))
                except json.JSONDecodeError:
                    try:
                        client_socket.sendall(b"Error: Invalid JSON command")
                    except:
                        pass  # Ignore errors when sending error response
                except Exception as e:
                    try:
                        client_socket.sendall(f"Error: {e}".encode('utf-8'))
                    except:
                        pass  # Ignore errors when sending error response

        except Exception:
            # Ignore any other exceptions during client handling
            pass
        finally:
            try:
                client_socket.close()
            except:
                pass  # Ignore errors when closing

    def stop(self):
        """Stop the server"""
        self.running = False
        if self.server_socket:
            self.server_socket.close()
        self.remove_pid_file()
        print("Todo server stopped")


def main():
    """Main entry point for the server"""
    server = TodoServer()

    def signal_handler(signum, frame):
        server.stop()
        sys.exit(0)

    # Set up signal handlers for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    server.start()


if __name__ == "__main__":
    main()