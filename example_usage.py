# Example usage of the todo application
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo.models import Task, TaskStatus
from todo.service import InMemoryTaskService
from todo.cli import TodoCLI

def example_usage():
    print("Evolution of Todo - Phase I Example Usage")
    print("=" * 50)
    
    # Create a service instance
    service = InMemoryTaskService()
    
    # Add some tasks
    print("\n1. Adding tasks:")
    task1 = service.add_task("Learn Python", "Complete Python tutorial")
    print(f"   Added task: {task1.id} - {task1.title}")
    
    task2 = service.add_task("Build Todo App", "Create a command-line todo application")
    print(f"   Added task: {task2.id} - {task2.title}")
    
    # List all tasks
    print("\n2. Listing all tasks:")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "X" if task.status == TaskStatus.COMPLETE else "O"
        print(f"   [{status}] {task.id} - {task.title}")
    
    # Update a task
    print("\n3. Updating a task:")
    updated_task = service.update_task(task1.id, title="Master Python", description="Complete advanced Python concepts")
    if updated_task:
        print(f"   Updated task: {updated_task.id} - {updated_task.title}")
    
    # Mark a task as complete
    print("\n4. Marking a task as complete:")
    completed_task = service.mark_complete(task1.id)
    if completed_task:
        print(f"   Marked complete: {completed_task.id} - {completed_task.title} [{completed_task.status.value}]")
    
    # List all tasks again to see changes
    print("\n5. All tasks after updates:")
    all_tasks = service.get_all_tasks()
    for task in all_tasks:
        status = "X" if task.status == TaskStatus.COMPLETE else "O"
        print(f"   [{status}] {task.id} - {task.title}")
    
    # Delete a task
    print("\n6. Deleting a task:")
    deleted = service.delete_task(task2.id)
    if deleted:
        print(f"   Deleted task with ID: {task2.id}")
    
    # Final list
    print("\n7. Final task list:")
    final_tasks = service.get_all_tasks()
    if final_tasks:
        for task in final_tasks:
            status = "X" if task.status == TaskStatus.COMPLETE else "O"
            print(f"   [{status}] {task.id} - {task.title}")
    else:
        print("   No tasks remaining")

if __name__ == "__main__":
    example_usage()