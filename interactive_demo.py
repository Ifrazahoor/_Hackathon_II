# Interactive demo of the todo application
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo.models import Task, TaskStatus
from todo.service import InMemoryTaskService
from todo.cli import TodoCLI

def interactive_demo():
    print("Evolution of Todo - Phase I Interactive Demo")
    print("=" * 50)
    print("This demo shows the application functionality in a single session")
    print()
    
    # Create a service instance that persists throughout the demo
    service = InMemoryTaskService()
    
    while True:
        print("\nChoose an option:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete")
        print("6. Mark Incomplete")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            title = input("Enter task title: ").strip()
            description = input("Enter task description (optional, press Enter to skip): ").strip()
            if not description:
                description = None
            
            try:
                task = service.add_task(title, description)
                print(f"Task added successfully with ID: {task.id}")
            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == "2":
            tasks = service.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nAll Tasks:")
                print("-" * 60)
                for task in tasks:
                    status = "X" if task.status == TaskStatus.COMPLETE else "O"
                    print(f"[{status}] ID: {task.id} | Title: {task.title}")
                    if task.description:
                        print(f"      Description: {task.description}")
                    print(f"      Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
                    print("-" * 60)
        
        elif choice == "3":
            task_id = input("Enter task ID to update: ").strip()
            task = service.get_task(task_id)
            if not task:
                print(f"Task with ID {task_id} not found")
                continue
            
            print(f"Current task: {task.title}")
            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            if not new_title:
                new_title = None
            
            print(f"Current description: {task.description}")
            new_description = input("Enter new description (press Enter to keep current): ").strip()
            if not new_description:
                new_description = None
                if task.description is None:
                    new_description = None
            elif new_description == task.description:
                new_description = None
            
            try:
                updated_task = service.update_task(task_id, new_title, new_description)
                if updated_task:
                    print(f"Task {task_id} updated successfully")
                else:
                    print(f"Task with ID {task_id} not found")
            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == "4":
            task_id = input("Enter task ID to delete: ").strip()
            success = service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Task with ID {task_id} not found")
        
        elif choice == "5":
            task_id = input("Enter task ID to mark complete: ").strip()
            task = service.mark_complete(task_id)
            if task:
                print(f"Task {task_id} marked as complete")
            else:
                print(f"Task with ID {task_id} not found")
        
        elif choice == "6":
            task_id = input("Enter task ID to mark incomplete: ").strip()
            task = service.mark_incomplete(task_id)
            if task:
                print(f"Task {task_id} marked as incomplete")
            else:
                print(f"Task with ID {task_id} not found")
        
        elif choice == "7":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1-7.")

if __name__ == "__main__":
    interactive_demo()