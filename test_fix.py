#!/usr/bin/env python3
"""
Test script for the new todo CLI architecture
"""
import subprocess
import sys
import time
import os

def run_command(cmd):
    """Run a command and return the result"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.stdout.strip(), result.stderr.strip(), result.returncode
    except Exception as e:
        return "", str(e), 1

def main():
    print("Testing the new todo CLI architecture...")

    # Wait a moment to ensure any old server processes have shut down
    time.sleep(1)

    # Test 1: Add a todo item
    print("\n1. Adding a todo item...")
    stdout, stderr, returncode = run_command("python -m src.todo_app add 'Test item 1'")
    print(f"   Command: python -m src.todo_app add 'Test item 1'")
    print(f"   Result: {stdout}")
    if stderr:
        print(f"   Error: {stderr}")
    print(f"   Return code: {returncode}")

    time.sleep(0.5)  # Give server a moment to process

    # Test 2: List todos to see if the item persists
    print("\n2. Listing todos to check persistence...")
    stdout, stderr, returncode = run_command("python -m src.todo_app list")
    print(f"   Command: python -m src.todo_app list")
    print(f"   Result: {stdout}")
    if stderr:
        print(f"   Error: {stderr}")
    print(f"   Return code: {returncode}")

    time.sleep(0.5)

    # Test 3: Add another item
    print("\n3. Adding another todo item...")
    stdout, stderr, returncode = run_command("python -m src.todo_app add 'Test item 2'")
    print(f"   Command: python -m src.todo_app add 'Test item 2'")
    print(f"   Result: {stdout}")
    if stderr:
        print(f"   Error: {stderr}")
    print(f"   Return code: {returncode}")

    time.sleep(0.5)

    # Test 4: List all todos again
    print("\n4. Listing all todos again...")
    stdout, stderr, returncode = run_command("python -m src.todo_app list")
    print(f"   Command: python -m src.todo_app list")
    print(f"   Result: {stdout}")
    if stderr:
        print(f"   Error: {stderr}")
    print(f"   Return code: {returncode}")

    time.sleep(0.5)

    # Test 5: Update an item
    print("\n5. Updating an item...")
    stdout, stderr, returncode = run_command("python -m src.todo_app update 1 'Updated test item 1'")
    print(f"   Command: python -m src.todo_app update 1 'Updated test item 1'")
    print(f"   Result: {stdout}")
    if stderr:
        print(f"   Error: {stderr}")
    print(f"   Return code: {returncode}")

    time.sleep(0.5)

    # Test 6: Complete an item
    print("\n6. Completing an item...")
    stdout, stderr, returncode = run_command("python -m src.todo_app complete 1")
    print(f"   Command: python -m src.todo_app complete 1")
    print(f"   Result: {stdout}")
    if stderr:
        print(f"   Error: {stderr}")
    print(f"   Return code: {returncode}")

    time.sleep(0.5)

    # Test 7: Final list to verify everything works
    print("\n7. Final list to verify all operations...")
    stdout, stderr, returncode = run_command("python -m src.todo_app list")
    print(f"   Command: python -m src.todo_app list")
    print(f"   Result: {stdout}")
    if stderr:
        print(f"   Error: {stderr}")
    print(f"   Return code: {returncode}")

    print("\nTest completed!")

if __name__ == "__main__":
    main()