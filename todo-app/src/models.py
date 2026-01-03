"""
Task data model for the Todo Console App.

This module defines the Task dataclass that represents a single todo item
in the system with all required attributes and methods.
"""
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Task:
    """
    Represents a single todo item in the system.
    
    Attributes:
        id: Auto-incrementing unique identifier
        title: Task title (1-200 characters)
        description: Optional task description (max 1000 characters)
        completed: Boolean flag indicating completion status (default False)
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last modified, or None if never updated
    """
    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime
    updated_at: datetime | None = None

    def to_display_string(self) -> str:
        """
        Returns a formatted string representation of the task for display purposes.
        
        Returns:
            Formatted string in the format "[ID] STATUS Title (Created: timestamp)"
            with description below if present
        """
        status_icon = "✓" if self.completed else "⬜"
        created_str = self.created_at.strftime("%Y-%m-%d %H:%M:%S")
        result = f"[{self.id}] {status_icon} {self.title} (Created: {created_str})"
        
        if self.description:
            result += f"\n    Description: {self.description}"
        
        if self.updated_at:
            updated_str = self.updated_at.strftime("%Y-%m-%d %H:%M:%S")
            result += f"\n    Updated: {updated_str}"
        
        return result