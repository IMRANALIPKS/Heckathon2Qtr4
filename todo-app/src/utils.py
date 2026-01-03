"""
Utility functions for the Todo Console App.

This module contains validation and helper functions used throughout the application.
"""
from datetime import datetime
from typing import Optional
from models import Task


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
    cleaned_title = title.strip()

    if not cleaned_title:
        raise ValueError("Error: Title must be 1-200 characters")

    if len(cleaned_title) > 200:
        raise ValueError("Error: Title must be 1-200 characters")

    return cleaned_title


def validate_description(description: str | None) -> str | None:
    """
    Validates and cleans a task description.

    Args:
        description: Raw description string to validate (can be None)

    Returns:
        Cleaned description string or None if input was None

    Raises:
        ValueError: If description exceeds length limit
    """
    if description is None:
        return None

    cleaned_description = description.strip()

    if not cleaned_description:
        return None

    if len(cleaned_description) > 1000:
        raise ValueError("Error: Description cannot exceed 1000 characters")

    return cleaned_description


def format_task_display(task: Task) -> str:
    """
    Formats a task for console display.

    Args:
        task: The task to format

    Returns:
        Formatted string representation of the task
    """
    return task.to_display_string()


def get_status_icon(completed: bool) -> str:
    """
    Gets the appropriate icon for task completion status.

    Args:
        completed: Whether the task is completed

    Returns:
        ✓ for completed tasks, ⬜ for pending tasks
    """
    return "✓" if completed else "⬜"


def confirm_action(prompt: str) -> bool:
    """
    Prompts user for confirmation of an action.

    Args:
        prompt: The confirmation message to display

    Returns:
        True if user confirmed (entered 'y'), False otherwise
    """
    response = input(f"{prompt} (y/n): ").strip().lower()
    return response == 'y'