"""
Entry point for the Todo CLI Application
Allows running as `python -m src.todo_app`
"""
import sys
from todo_app.cli.main import main

if __name__ == "__main__":
    sys.exit(main())