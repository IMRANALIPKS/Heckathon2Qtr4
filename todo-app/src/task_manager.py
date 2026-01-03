"""
Task management functions for the Todo Console App.

This module contains all the business logic for CRUD operations on tasks.
"""
from datetime import datetime
from typing import Optional
from models import Task
from utils import validate_title, validate_description


# Initialize in-memory storage
_tasks: list[Task] = []
_next_id: int = 1


def create_task(title: str, description: str | None = None) -> Task:
    """
    Creates a new task with the provided title and description.

    Args:
        title: Task title (1-200 characters)
        description: Optional task description (max 1000 characters)

    Returns:
        New Task object with auto-generated ID and timestamps

    Raises:
        ValueError: If title validation fails
    """
    global _next_id

    # Validate inputs
    validated_title = validate_title(title)
    validated_description = validate_description(description)

    # Create new task
    new_task = Task(
        id=_next_id,
        title=validated_title,
        description=validated_description,
        completed=False,
        created_at=datetime.now()
    )

    # Add to list and increment ID
    _tasks.append(new_task)
    _next_id += 1

    return new_task


def get_all_tasks() -> list[Task]:
    """
    Gets all tasks in the system.

    Returns:
        List of all Task objects, or empty list if none exist
    """
    return _tasks


def get_task_by_id(task_id: int) -> Task | None:
    """
    Gets a specific task by its ID.

    Args:
        task_id: ID of the task to retrieve

    Returns:
        Task object if found, None otherwise
    """
    for task in _tasks:
        if task.id == task_id:
            return task
    return None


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
    task = get_task_by_id(task_id)
    if not task:
        return None

    # Update title if provided
    if title is not None:
        task.title = validate_title(title)

    # Update description if provided
    if description is not None:
        task.description = validate_description(description)

    # Update the updated_at timestamp
    task.updated_at = datetime.now()

    return task


def delete_task(task_id: int) -> bool:
    """
    Deletes a task by its ID.

    Args:
        task_id: ID of the task to delete

    Returns:
        True if task was deleted, False if task not found
    """
    global _tasks
    initial_length = len(_tasks)

    # Filter out the task with the given ID
    _tasks = [task for task in _tasks if task.id != task_id]

    # Return True if a task was removed
    return len(_tasks) < initial_length


def toggle_task_status(task_id: int) -> Task | None:
    """
    Toggles the completion status of a task.

    Args:
        task_id: ID of the task to toggle

    Returns:
        Updated Task object if successful, None if task not found
    """
    task = get_task_by_id(task_id)
    if not task:
        return None

    # Toggle the completion status
    task.completed = not task.completed

    # Update the updated_at timestamp
    task.updated_at = datetime.now()

    return task