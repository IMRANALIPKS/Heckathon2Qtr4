# Internal Interface Contracts: Task CRUD Operations

## Overview
This document defines the internal function interfaces for the Todo Console App. Since this is a console application without external APIs, these contracts specify the expected behavior of internal modules and functions.

## Module: models.py

### Task Dataclass
```python
@dataclass
class Task:
    id: int
    title: str
    description: str | None
    completed: bool
    created_at: datetime
    updated_at: datetime | None = None
    
    def to_display_string(self) -> str:
        """Returns formatted string for console display"""
```

## Module: utils.py

### Validation Functions
```python
def validate_title(title: str) -> str:
    """
    Validates and cleans a task title.
    
    Args:
        title: Raw title string to validate
        
    Returns:
        Cleaned title string (whitespace trimmed)
        
    Raises:
        ValueError: If title is empty or exceeds 200 characters
    """

def validate_description(description: str | None) -> str | None:
    """
    Validates and cleans a task description.
    
    Args:
        description: Raw description string to validate (can be None)
        
    Returns:
        Cleaned description string or None if input was None
        
    Raises:
        ValueError: If description exceeds 1000 characters
    """

def format_task_display(task: Task) -> str:
    """
    Formats a task for console display.
    
    Args:
        task: Task object to format
        
    Returns:
        Formatted string in format "[ID] STATUS Title (Created: timestamp)"
    """

def get_status_icon(completed: bool) -> str:
    """
    Gets the appropriate icon for task completion status.
    
    Args:
        completed: Whether the task is completed
        
    Returns:
        "✓" for completed tasks, "⬜" for pending tasks
    """

def confirm_action(prompt: str) -> bool:
    """
    Prompts user for confirmation of an action.
    
    Args:
        prompt: Confirmation message to display
        
    Returns:
        True if user enters 'y', False otherwise
    """
```

## Module: task_manager.py

### Business Logic Functions
```python
def create_task(title: str, description: str | None = None) -> Task:
    """
    Creates a new task with the provided title and description.
    
    Args:
        title: Task title (1-200 characters)
        description: Optional task description (max 1000 characters)
        
    Returns:
        New Task object with auto-generated ID and timestamps
    """

def get_all_tasks() -> list[Task]:
    """
    Gets all tasks in the system.
    
    Returns:
        List of all Task objects, or empty list if none exist
    """

def get_task_by_id(task_id: int) -> Task | None:
    """
    Gets a specific task by its ID.
    
    Args:
        task_id: ID of the task to retrieve
        
    Returns:
        Task object if found, None otherwise
    """

def update_task(task_id: int, title: str | None = None, description: str | None = None) -> Task | None:
    """
    Updates an existing task with new values.
    
    Args:
        task_id: ID of the task to update
        title: New title (if provided)
        description: New description (if provided)
        
    Returns:
        Updated Task object if successful, None if task not found
    """

def delete_task(task_id: int) -> bool:
    """
    Deletes a task by its ID.
    
    Args:
        task_id: ID of the task to delete
        
    Returns:
        True if task was deleted, False if task not found
    """

def toggle_task_status(task_id: int) -> Task | None:
    """
    Toggles the completion status of a task.
    
    Args:
        task_id: ID of the task to toggle
        
    Returns:
        Updated Task object if successful, None if task not found
    """
```

## Module: main.py

### UI and Control Flow Functions
```python
def display_menu() -> None:
    """Displays the main menu options to the user."""

def get_user_choice() -> str:
    """Gets and returns the user's menu choice."""

def handle_add_task() -> None:
    """Handles the task addition flow."""

def handle_view_tasks() -> None:
    """Handles displaying all tasks."""

def handle_update_task() -> None:
    """Handles the task update flow."""

def handle_delete_task() -> None:
    """Handles the task deletion flow."""

def handle_mark_complete() -> None:
    """Handles toggling task completion status."""

def main() -> None:
    """Main application loop."""
```