"""
Command-line interface for the Todo application.

This module handles user input and output for the console application.
It uses argparse for command parsing and provides a simple menu loop interface.
"""

import argparse
from typing import Optional
from .models import Task
from .service import TaskService


class TodoCLI:
    """
    Command-line interface for the Todo application.
    
    This class handles all user interaction through the console.
    It's designed to be replaceable with a web interface in future phases.
    """
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the CLI with a task service.
        
        Args:
            task_service: The service to use for task operations
        """
        self.task_service = task_service
        self.parser = self._create_parser()
    
    def _create_parser(self) -> argparse.ArgumentParser:
        """Create and configure the argument parser."""
        parser = argparse.ArgumentParser(
            description="A command-line todo application"
        )

        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Add command
        add_parser = subparsers.add_parser('add', help='Add a new task')
        add_parser.add_argument('title', nargs='?', help='Task title (optional - will prompt if not provided)')
        add_parser.add_argument('--description', '-d', help='Task description')

        # List command
        list_parser = subparsers.add_parser('list', help='List all tasks')

        # Update command
        update_parser = subparsers.add_parser('update', help='Update a task')
        update_parser.add_argument('id', help='Task ID')
        update_parser.add_argument('--title', help='New task title')
        update_parser.add_argument('--description', '-d', help='New task description')

        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete a task')
        delete_parser.add_argument('id', help='Task ID')

        # Complete command
        complete_parser = subparsers.add_parser('complete', help='Mark task as complete')
        complete_parser.add_argument('id', help='Task ID')

        # Incomplete command
        incomplete_parser = subparsers.add_parser('incomplete', help='Mark task as incomplete')
        incomplete_parser.add_argument('id', help='Task ID')

        return parser
    
    def run(self):
        """Run the main CLI loop."""
        import sys

        # Check if help is requested
        if len(sys.argv) > 1 and (sys.argv[1] == '--help' or sys.argv[1] == '-h'):
            print("="*50)
            print("           TODO APPLICATION MENU")
            print("="*50)
            print("1. add                 Add a new task")
            print("2. list                List all tasks")
            print("3. update              Update a task")
            print("4. delete              Delete a task")
            print("5. complete            Mark task as complete")
            print("6. incomplete          Mark task as incomplete")
            print("7. exit                Exit the application")
            print("="*50)
            print("\nFor command-line usage: python -m src.todo.main [command] [args]")
            print("For interactive mode: python -m src.todo.main")
            return

        # If specific command is provided, use command-line mode
        if len(sys.argv) > 1 and sys.argv[1] in ['add', 'list', 'update', 'delete', 'complete', 'incomplete']:
            args = self.parser.parse_args()

            if args.command == 'add':
                self.handle_add(args)
            elif args.command == 'list':
                self.handle_list(args)
            elif args.command == 'update':
                self.handle_update(args)
            elif args.command == 'delete':
                self.handle_delete(args)
            elif args.command == 'complete':
                self.handle_mark_complete(args)
            elif args.command == 'incomplete':
                self.handle_mark_incomplete(args)
            else:
                self.interactive_mode()  # Show menu if invalid command
        else:
            # Interactive mode
            self.interactive_mode()

    def interactive_mode(self):
        """Run the interactive menu system."""
        while True:
            print("\n" + "="*50)
            print("           TODO APPLICATION MENU")
            print("="*50)
            print("1. add                 Add a new task")
            print("2. list                List all tasks")
            print("3. update              Update a task")
            print("4. delete              Delete a task")
            print("5. complete            Mark task as complete")
            print("6. incomplete          Mark task as incomplete")
            print("7. exit                Exit the application")
            print("="*50)

            choice = input("Select an option (1-7): ").strip().lower()

            if choice == '1' or choice == 'add':
                self.interactive_add()
            elif choice == '2' or choice == 'list':
                self.handle_list(None)
            elif choice == '3' or choice == 'update':
                self.interactive_update()
            elif choice == '4' or choice == 'delete':
                self.interactive_delete()
            elif choice == '5' or choice == 'complete':
                self.interactive_complete()
            elif choice == '6' or choice == 'incomplete':
                self.interactive_incomplete()
            elif choice == '7' or choice == 'exit':
                print("Goodbye!")
                break
            else:
                print("Invalid option. Please select 1-7.")

    def interactive_add(self):
        """Interactive task addition."""
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Title cannot be empty.")
                return

            desc_choice = input("Add description? (y/n): ").strip().lower()
            if desc_choice == 'y':
                description = input("Enter description: ").strip()
            else:
                description = None

            task = self.task_service.add_task(title, description)
            print(f"Task added successfully! ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def interactive_update(self):
        """Interactive task update."""
        task_id = input("Enter task ID to update: ").strip()
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found")
            return

        print(f"Current title: {task.title}")
        new_title = input("Enter new title (press Enter to keep current): ").strip()
        if not new_title:
            new_title = None

        print(f"Current description: {task.description}")
        new_desc = input("Enter new description (press Enter to keep current): ").strip()
        if not new_desc:
            new_desc = None

        try:
            updated_task = self.task_service.update_task(task_id, new_title, new_desc)
            if updated_task:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Task with ID {task_id} not found")
        except ValueError as e:
            print(f"Error: {e}")

    def interactive_delete(self):
        """Interactive task deletion."""
        task_id = input("Enter task ID to delete: ").strip()
        success = self.task_service.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully")
        else:
            print(f"Task with ID {task_id} not found")

    def interactive_complete(self):
        """Interactive mark complete."""
        task_id = input("Enter task ID to mark complete: ").strip()
        task = self.task_service.mark_complete(task_id)
        if task:
            print(f"Task {task_id} marked as complete")
        else:
            print(f"Task with ID {task_id} not found")

    def interactive_incomplete(self):
        """Interactive mark incomplete."""
        task_id = input("Enter task ID to mark incomplete: ").strip()
        task = self.task_service.mark_incomplete(task_id)
        if task:
            print(f"Task {task_id} marked as incomplete")
        else:
            print(f"Task with ID {task_id} not found")
    
    def handle_add(self, args):
        """Handle the add command."""
        try:
            # If title is not provided as an argument, prompt interactively
            if args.title is None:
                title = input("Enter task title: ").strip()

                # Ask for description interactively
                desc_choice = input("Add description? (y/n): ").strip().lower()
                if desc_choice == 'y':
                    description = input("Enter description: ").strip()
                else:
                    description = None
            else:
                # Use the provided arguments
                title = args.title
                description = args.description

            task = self.task_service.add_task(title, description)
            print(f"Task added successfully! ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_list(self, args):
        """Handle the list command."""
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        print("All Tasks:")
        print("-" * 60)
        for task in tasks:
            status = "✓" if task.status == "complete" else "○"
            print(f"[{status}] ID: {task.id} | Title: {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
            print(f"      Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print("-" * 60)
    
    def handle_update(self, args):
        """Handle the update command."""
        try:
            task = self.task_service.update_task(args.id, args.title, args.description)
            if task:
                print(f"Task {args.id} updated successfully")
            else:
                print(f"Task with ID {args.id} not found")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_delete(self, args):
        """Handle the delete command."""
        success = self.task_service.delete_task(args.id)
        if success:
            print(f"Task {args.id} deleted successfully")
        else:
            print(f"Task with ID {args.id} not found")
    
    def handle_mark_complete(self, args):
        """Handle the mark complete command."""
        task = self.task_service.mark_complete(args.id)
        if task:
            print(f"Task {args.id} marked as complete")
        else:
            print(f"Task with ID {args.id} not found")
    
    def handle_mark_incomplete(self, args):
        """Handle the mark incomplete command."""
        task = self.task_service.mark_incomplete(args.id)
        if task:
            print(f"Task {args.id} marked as incomplete")
        else:
            print(f"Task with ID {args.id} not found")