"""
Main module for the Todo Console App.

This module contains the UI and control flow for the application.
"""
from task_manager import (
    create_task, get_all_tasks, get_task_by_id,
    update_task, delete_task, toggle_task_status
)
from utils import confirm_action
from models import Task
from typing import Optional


def display_menu() -> None:
    """Displays the main menu options to the user."""
    print("\n\n~~~Welcome to my 2nd HACKATHON - Phase-I~~~")
    print("===========================================")
    print("\nTodo Console App")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Exit")
    print("----.----.----.----.----.----.----.----.----\n")

def get_user_choice() -> str:
    """
    Gets and returns the user's menu choice.

    Returns:
        The user's input as a string
    """
    return input("\nEnter your choice (1-6): ").strip()


def handle_add_task() -> None:
    """Handles the task addition flow."""
    try:
        title = input("Enter task title: ").strip()

        description_input = input("Enter task description (optional, press Enter to skip): ").strip()
        description = description_input if description_input else None

        task = create_task(title, description)
        print(f"✓ Task added successfully! \n [ID is created: {task.id}]")
    except ValueError as e:
        print(f"{e}")


def handle_view_tasks() -> None:
    """Handles displaying all tasks."""
    tasks = get_all_tasks()

    if not tasks:
        print("No tasks yet. Add one to get started!")
        return

    for task in tasks:
        print(task.to_display_string())


def handle_update_task() -> None:
    """Handles the task update flow."""
    try:
        task_id_input = input("Enter task ID to update: ").strip()
        task_id = int(task_id_input)

        task = get_task_by_id(task_id)
        if not task:
            print(f"Error: Task {task_id} not found")
            return

        new_title_input = input(f"Enter new title (current: '{task.title}', press Enter to skip): ").strip()
        new_title = new_title_input if new_title_input else None

        new_description_input = input(f"Enter new description (current: '{task.description or 'None'}', press Enter to skip): ").strip()
        new_description = new_description_input if new_description_input else None

        # If no changes were provided, return
        if new_title is None and new_description is None:
            print("No changes provided. Task not updated.")
            return

        updated_task = update_task(task_id, new_title, new_description)
        if updated_task:
            print(f"✓ Task {task_id} updated successfully!")
        else:
            print(f"Error: Task {task_id} not found")

    except ValueError:
        print("Error: Please enter a valid task ID (number)")


def handle_delete_task() -> None:
    """Handles the task deletion flow."""
    try:
        task_id_input = input("Enter task ID to delete: ").strip()
        task_id = int(task_id_input)

        task = get_task_by_id(task_id)
        if not task:
            print(f"Error: Task {task_id} not found")
            return

        if confirm_action(f"Delete '{task.title}'?"):
            if delete_task(task_id):
                print(f"✓ Task {task_id} deleted successfully!")
            else:
                print(f"Error: Task {task_id} not found")
        else:
            print("Deletion cancelled.")

    except ValueError:
        print("Error: Please enter a valid task ID (number)")


def handle_mark_complete() -> None:
    """Handles toggling task completion status."""
    try:
        task_id_input = input("Enter task ID to toggle status: ").strip()
        task_id = int(task_id_input)

        task = get_task_by_id(task_id)
        if not task:
            print(f"Error: Task {task_id} not found")
            return

        updated_task = toggle_task_status(task_id)
        if updated_task:
            status = "completed" if updated_task.completed else "pending"
            print(f"✓ Task {task_id} marked as {status}!")
        else:
            print(f"Error: Task {task_id} not found")

    except ValueError:
        print("Error: Please enter a valid task ID (number)")


def main() -> None:
    """Main application loop."""
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == "1":
            handle_add_task()
        elif choice == "2":
            handle_view_tasks()
        elif choice == "3":
            handle_update_task()
        elif choice == "4":
            handle_delete_task()
        elif choice == "5":
            handle_mark_complete()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Error: Invalid choice. Please enter a number between 1-6.")


if __name__ == "__main__":
    main()