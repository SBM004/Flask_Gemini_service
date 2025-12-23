#!/usr/bin/env python
"""
Pre-commit hook: run formatting and linting for Python codebase.
"""
import subprocess
import sys

commands = [
    [sys.executable, '-m', 'black', 'src', 'tests'],
    [sys.executable, '-m', 'isort', 'src', 'tests'],
    [sys.executable, '-m', 'flake8', 'src', 'tests'],
]

for cmd in commands:
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print(f"Command failed: {' '.join(cmd)}")
        sys.exit(result.returncode)
