# Flask Gemini Service

## Problem
A scalable, secure, and modular notification service is needed for modern applications. Existing solutions are often monolithic, insecure, or hard to extend.

## Solution
This project provides a production-ready, open-source notification service built with Flask, following best practices for security, modularity, and maintainability.

## Architecture
- **src/**: Core logic (models, routes, services)
- **config/**: Configuration and environment setup
- **tests/**: Unit and integration tests
- **docs/**: Architecture and contribution docs
- **scripts/**: Automation and utilities

## Tech Stack
- Python 3.x
- Flask
- SQLAlchemy
- python-dotenv
- pytest

## Features
- Modular, SOLID-compliant codebase
- Secure by default (no hardcoded secrets)
- Easy to extend and maintain
- Clear separation of concerns
- Ready for CI/CD and containerization

## Setup
1. Clone the repo
2. Copy `config/.env.example` to `.env` and fill in values
3. Install dependencies: `pip install -r requirement.txt`
4. Run: `python -m src.app`

## Usage
- Extend by adding new models/routes in `src/`
- Configuration via `.env` and `config/`
- Run tests: `pytest tests/`

## Value
- Recruiter- and reviewer-friendly
- Secure, professional, and production-ready
- Easy to understand, run, and extend

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md)

## Security
See [SECURITY.md](SECURITY.md)

## License
MIT
