# Test file to verify the todo application structure
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from todo.models import Task, TaskStatus
    from todo.service import InMemoryTaskService
    from todo.cli import TodoCLI
    from todo.main import main
    
    print("All modules imported successfully!")
    print("Project structure is correct.")
    
    # Test creating a simple task
    task = Task.create("Test task", "This is a test description")
    print(f"Created task: ID={task.id}, Title={task.title}, Status={task.status.value}")
    
    # Test the service
    service = InMemoryTaskService()
    added_task = service.add_task("Test task from service", "Service test description")
    print(f"Added task via service: ID={added_task.id}")
    
    all_tasks = service.get_all_tasks()
    print(f"Total tasks in service: {len(all_tasks)}")
    
except ImportError as e:
    print(f"Import error: {e}")
except Exception as e:
    print(f"Error: {e}")