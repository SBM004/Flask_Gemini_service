#!/bin/bash
# Format, lint, and test before commit
black src tests
isort src tests
flake8 src tests
pytest
