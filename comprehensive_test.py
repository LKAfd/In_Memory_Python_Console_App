#!/usr/bin/env python3
"""
Comprehensive test script for the todo CLI fix
"""
import subprocess
import time
import sys

def run_command(cmd):
    """Run a command and return the result"""
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"  Return code: {result.returncode}")
    print(f"  Stdout: {result.stdout.strip()}")
    if result.stderr.strip():
        print(f"  Stderr: {result.stderr.strip()}")
    print()
    return result.stdout.strip(), result.stderr.strip(), result.returncode

def main():
    print("=== Comprehensive Test of Todo CLI Fix ===\n")

    # Clean up any previous server processes if they exist
    time.sleep(1)

    # Test 1: Add a todo item
    print("1. Testing ADD command...")
    stdout, stderr, rc = run_command("python todo add 'Buy groceries'")
    if "Added todo" in stdout:
        print("✓ ADD command works\n")
    else:
        print("✗ ADD command failed\n")

    # Test 2: List todos to check persistence
    print("2. Testing LIST command to verify persistence...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo list")
    if "Buy groceries" in stdout and "[ ]" in stdout:
        print("✓ LIST command works and shows added item\n")
    else:
        print("✗ LIST command failed or doesn't show added item\n")

    # Test 3: Add another item
    print("3. Testing ADD command with second item...")
    stdout, stderr, rc = run_command("python todo add 'Walk the dog'")
    if "Added todo" in stdout:
        print("✓ ADD command works for second item\n")
    else:
        print("✗ ADD command failed for second item\n")

    # Test 4: List all items
    print("4. Testing LIST command to show all items...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo list")
    if "Buy groceries" in stdout and "Walk the dog" in stdout:
        print("✓ LIST command shows all items\n")
    else:
        print("✗ LIST command doesn't show all items\n")

    # Test 5: Update an item
    print("5. Testing UPDATE command...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo update 1 'Buy groceries and cook dinner'")
    if "Updated todo" in stdout:
        print("✓ UPDATE command works\n")
    else:
        print("✗ UPDATE command failed\n")

    # Test 6: Verify update
    print("6. Testing LIST command to verify update...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo list")
    if "cook dinner" in stdout and "Buy groceries" not in stdout.replace("cook dinner", ""):
        print("✓ Update is reflected in LIST\n")
    else:
        print("✗ Update not reflected in LIST\n")

    # Test 7: Complete an item
    print("7. Testing COMPLETE command...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo complete 1")
    if "Completed todo" in stdout:
        print("✓ COMPLETE command works\n")
    else:
        print("✗ COMPLETE command failed\n")

    # Test 8: Verify completion
    print("8. Testing LIST command to verify completion...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo list")
    if "[x]" in stdout and "cook dinner" in stdout:
        print("✓ Completion is reflected in LIST\n")
    else:
        print("✗ Completion not reflected in LIST\n")

    # Test 9: Delete an item
    print("9. Testing DELETE command...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo delete 2")
    if "Deleted todo" in stdout:
        print("✓ DELETE command works\n")
    else:
        print("✗ DELETE command failed\n")

    # Test 10: Verify deletion
    print("10. Testing LIST command to verify deletion...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo list")
    if "Walk the dog" not in stdout:
        print("✓ Deletion is reflected in LIST\n")
    else:
        print("✗ Deletion not reflected in LIST\n")

    # Final verification
    print("11. Final verification - LIST to see remaining items...")
    time.sleep(0.5)
    stdout, stderr, rc = run_command("python todo list")
    print(f"Final list: {stdout}")

    if "cook dinner" in stdout and "[x]" in stdout and "Walk the dog" not in stdout:
        print("\n✓ All operations work correctly! The fix is successful!")
    else:
        print("\n✗ Some operations failed.")

    print("\n=== Test Complete ===")

if __name__ == "__main__":
    main()