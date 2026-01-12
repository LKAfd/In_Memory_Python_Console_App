import os
import tempfile
import time

# Clean up any existing server files
socket_path = os.path.join(tempfile.gettempdir(), 'todo_app_server.sock')
pid_path = os.path.join(tempfile.gettempdir(), 'todo_app_server.pid')

if os.path.exists(socket_path):
    os.remove(socket_path)

if os.path.exists(pid_path):
    os.remove(pid_path)

print("Cleaned up any existing server files")

# Now run a sequence of commands manually
os.system("python todo add \"First test item\"")
time.sleep(1)
os.system("python todo add \"Second test item\"")
time.sleep(1)
os.system("python todo list")
time.sleep(1)
os.system("python todo update 1 \"Updated first test item\"")
time.sleep(1)
os.system("python todo complete 1")
time.sleep(1)
os.system("python todo list")
time.sleep(1)
os.system("python todo delete 2")
time.sleep(1)
os.system("python todo list")