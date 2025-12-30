# Evolution of Todo - Phase I

This is the first phase of the Evolution of Todo project: an in-memory Python console application that demonstrates the evolution of a simple command-line application into a complex, distributed system.

## Prerequisites

- Python 3.13+
- UV package manager
- For Windows users: WSL2 recommended for best compatibility

## Setup

1. Clone the repository
2. Install UV if not already installed: `pip install uv`
3. Install dependencies: `uv sync`
4. Run the application: `uv run todo`

## Usage

The application provides the following commands:

- `add`: Add a new task
- `list`: List all tasks
- `update`: Update an existing task
- `delete`: Delete a task
- `complete`: Mark a task as complete
- `incomplete`: Mark a task as incomplete

For detailed usage information, run: `todo --help`

## Architecture

The application follows a clean architecture pattern with distinct layers:

- **CLI Layer**: Handles user input and output
- **Service Layer**: Contains business logic and in-memory storage
- **Model Layer**: Defines data structures

This architecture is designed to support future evolution to file storage, database persistence, web interface, and microservices.