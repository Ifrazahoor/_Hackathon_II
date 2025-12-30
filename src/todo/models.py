"""
Task data models for the Todo application.

This module defines the data structures used by the application.
All models are designed to support future evolution to persistence layers.
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional
import uuid


class TaskStatus(Enum):
    """Status of a task."""
    INCOMPLETE = "incomplete"
    COMPLETE = "complete"


@dataclass
class Task:
    """
    Represents a single todo task.
    
    This model is designed to be compatible with future persistence layers
    and supports all required fields for Phase I functionality.
    """
    id: str
    title: str
    description: Optional[str]
    status: TaskStatus
    created_at: datetime
    
    @classmethod
    def create(cls, title: str, description: Optional[str] = None) -> 'Task':
        """
        Create a new task with a unique ID and current timestamp.
        
        Args:
            title: The task title
            description: Optional task description
            
        Returns:
            A new Task instance
        """
        # Generate a short ID from UUID
        full_uuid = str(uuid.uuid4())
        short_id = full_uuid[:8]
        
        return cls(
            id=short_id,
            title=title,
            description=description,
            status=TaskStatus.INCOMPLETE,
            created_at=datetime.now()
        )


class TaskValidator:
    """Validates task data according to business rules."""
    
    @staticmethod
    def validate_title(title: str) -> bool:
        """
        Validate that a title is acceptable.
        
        Args:
            title: The title to validate
            
        Returns:
            True if valid, False otherwise
        """
        return title is not None and len(title.strip()) > 0
    
    @staticmethod
    def validate_description(description: Optional[str]) -> bool:
        """
        Validate that a description is acceptable.
        
        Args:
            description: The description to validate
            
        Returns:
            True if valid, False otherwise
        """
        if description is None:
            return True
        # Limit description length to prevent excessive memory usage
        return len(description) <= 1000