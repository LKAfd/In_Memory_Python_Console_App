#!/usr/bin/env python3
"""
Simple test to verify the todo CLI works
"""
import subprocess
import time

def run_cmd(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print(f"Command: {cmd}")
    print(f"Return code: {result.returncode}")
    print(f"Stdout: {result.stdout}")
    print(f"Stderr: {result.stderr}")
    print("---")
    return result

print("Starting simple test...")

# Add an item
result = run_cmd("python todo add 'First test item'")

time.sleep(1)  # Wait for server to process

# List items
result = run_cmd("python todo list")

time.sleep(1)

# Add another item
result = run_cmd("python todo add 'Second test item'")

time.sleep(1)

# List again to see if both items are there
result = run_cmd("python todo list")

print("Test completed!")