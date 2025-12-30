"""
Service layer for the Todo application.

This module contains the business logic for task management.
The service layer is abstracted to support future persistence implementations.
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from .models import Task, TaskStatus, TaskValidator


class TaskService(ABC):
    """Abstract interface for task management operations."""
    
    @abstractmethod
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task.
        
        Args:
            title: The task title
            description: Optional task description
            
        Returns:
            The created task
        """
        pass
    
    @abstractmethod
    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The task if found, None otherwise
        """
        pass
    
    @abstractmethod
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.
        
        Returns:
            List of all tasks
        """
        pass
    
    @abstractmethod
    def update_task(self, task_id: str, title: Optional[str] = None, 
                   description: Optional[str] = None) -> Optional[Task]:
        """
        Update a task's title or description.
        
        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)
            
        Returns:
            Updated task if successful, None if task not found
        """
        pass
    
    @abstractmethod
    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if deleted, False if task not found
        """
        pass
    
    @abstractmethod
    def mark_complete(self, task_id: str) -> Optional[Task]:
        """
        Mark a task as complete.
        
        Args:
            task_id: The ID of the task to mark complete
            
        Returns:
            Updated task if successful, None if task not found
        """
        pass
    
    @abstractmethod
    def mark_incomplete(self, task_id: str) -> Optional[Task]:
        """
        Mark a task as incomplete.
        
        Args:
            task_id: The ID of the task to mark incomplete
            
        Returns:
            Updated task if successful, None if task not found
        """
        pass


class InMemoryTaskService(TaskService):
    """
    In-memory implementation of TaskService.
    
    This implementation stores tasks in memory only, as required for Phase I.
    It's designed to be replaced with a persistent implementation in future phases.
    """
    
    def __init__(self):
        """Initialize the in-memory task storage."""
        self._tasks: Dict[str, Task] = {}
    
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        # Validate inputs
        if not TaskValidator.validate_title(title):
            raise ValueError("Title cannot be empty")
        if not TaskValidator.validate_description(description):
            raise ValueError("Description is too long")
        
        # Create task
        task = Task.create(title, description)
        
        # Store in memory
        self._tasks[task.id] = task
        
        return task
    
    def get_task(self, task_id: str) -> Optional[Task]:
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        return list(self._tasks.values())
    
    def update_task(self, task_id: str, title: Optional[str] = None, 
                   description: Optional[str] = None) -> Optional[Task]:
        task = self.get_task(task_id)
        if task is None:
            return None
        
        # Use existing values if not provided
        new_title = title if title is not None else task.title
        new_description = description if description is not None else task.description
        
        # Validate inputs
        if not TaskValidator.validate_title(new_title):
            raise ValueError("Title cannot be empty")
        if not TaskValidator.validate_description(new_description):
            raise ValueError("Description is too long")
        
        # Update task
        updated_task = Task(
            id=task.id,
            title=new_title,
            description=new_description,
            status=task.status,
            created_at=task.created_at
        )
        
        # Store updated task
        self._tasks[task_id] = updated_task
        
        return updated_task
    
    def delete_task(self, task_id: str) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def mark_complete(self, task_id: str) -> Optional[Task]:
        task = self.get_task(task_id)
        if task is None:
            return None
        
        # Create updated task with complete status
        updated_task = Task(
            id=task.id,
            title=task.title,
            description=task.description,
            status=TaskStatus.COMPLETE,
            created_at=task.created_at
        )
        
        # Store updated task
        self._tasks[task_id] = updated_task
        
        return updated_task
    
    def mark_incomplete(self, task_id: str) -> Optional[Task]:
        task = self.get_task(task_id)
        if task is None:
            return None
        
        # Create updated task with incomplete status
        updated_task = Task(
            id=task.id,
            title=task.title,
            description=task.description,
            status=TaskStatus.INCOMPLETE,
            created_at=task.created_at
        )
        
        # Store updated task
        self._tasks[task_id] = updated_task
        
        return updated_task