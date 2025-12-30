"""
Main entry point for the Todo application.

This module initializes the application components and starts the CLI.
It implements dependency injection to connect the various layers.
"""

from .service import InMemoryTaskService
from .cli import TodoCLI


def main():
    """
    Main entry point for the application.
    
    Initializes the service layer and CLI, then starts the application loop.
    """
    # Initialize the service layer
    task_service = InMemoryTaskService()
    
    # Initialize the CLI with the service
    cli = TodoCLI(task_service)
    
    # Start the application
    try:
        cli.run()
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()