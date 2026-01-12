import socket
import json
import time

def test_server_connection():
    # Try to connect to the server
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect(('localhost', 9876))

        # Send a test command
        command_data = {
            'command': 'add',
            'args': {'title': 'Test item from direct connection'}
        }

        command_json = json.dumps(command_data)
        client_socket.sendall(command_json.encode('utf-8'))

        # Receive response
        response_data = b""
        while True:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            response_data += chunk

        response = response_data.decode('utf-8').strip()
        print(f"Server response to add: {response}")

        # Now try to list
        command_data = {
            'command': 'list',
            'args': {}
        }

        command_json = json.dumps(command_data)
        client_socket.sendall(command_json.encode('utf-8'))

        # Receive response
        response_data = b""
        while True:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            response_data += chunk

        response = response_data.decode('utf-8').strip()
        print(f"Server response to list: {response}")

    except ConnectionRefusedError:
        print("Could not connect to server. Server may not be running.")
    except Exception as e:
        print(f"Error connecting to server: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    print("Testing server connection...")
    test_server_connection()