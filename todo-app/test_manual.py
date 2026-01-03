"""
Manual testing script for the Todo Console App.

This script tests all 5 features of the application:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete

It also tests valid inputs, invalid inputs, and edge cases.
"""
import sys
import os
from datetime import datetime

# Add src directory to path to import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.task_manager import (
    create_task, get_all_tasks, get_task_by_id,
    update_task, delete_task, toggle_task_status
)
from src.utils import validate_title, validate_description, confirm_action
from src.models import Task


def test_add_task():
    """Test adding tasks with valid and invalid inputs."""
    print("Testing Add Task functionality...")

    # Test valid task creation
    task1 = create_task("Test Task 1", "This is a test task")
    assert task1.title == "Test Task 1"
    assert task1.description == "This is a test task"
    assert task1.completed == False
    print("+ Valid task creation works")

    # Test task with no description
    task2 = create_task("Test Task 2")
    assert task2.title == "Test Task 2"
    assert task2.description is None
    print("+ Task with no description works")

    # Test invalid title (empty)
    try:
        create_task("")
        assert False, "Should have raised ValueError"
    except ValueError:
        print("+ Empty title validation works")

    # Test invalid title (too long)
    try:
        create_task("a" * 201)
        assert False, "Should have raised ValueError"
    except ValueError:
        print("+ Long title validation works")

    # Test invalid description (too long)
    try:
        create_task("Valid Title", "a" * 1001)
        assert False, "Should have raised ValueError"
    except ValueError:
        print("+ Long description validation works")


def test_view_tasks():
    """Test viewing tasks."""
    print("\nTesting View Tasks functionality...")

    # Clear existing tasks and add some for testing
    global _tasks
    from src.task_manager import _tasks
    _tasks.clear()  # Reset for clean test

    create_task("First Task", "Description for first task")
    create_task("Second Task")

    tasks = get_all_tasks()
    assert len(tasks) == 2
    print("+ Get all tasks works")

    # Test empty list
    _tasks.clear()
    empty_tasks = get_all_tasks()
    assert len(empty_tasks) == 0
    print("+ Empty task list works")


def test_update_task():
    """Test updating tasks."""
    print("\nTesting Update Task functionality...")

    # Reset and add a task for testing
    from src.task_manager import _tasks
    _tasks.clear()

    task = create_task("Original Title", "Original Description")
    original_id = task.id

    # Test updating title
    updated_task = update_task(original_id, "Updated Title")
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Original Description"
    print("+ Title update works")

    # Test updating description
    updated_task = update_task(original_id, description="Updated Description")
    assert updated_task.title == "Updated Title"
    assert updated_task.description == "Updated Description"
    print("+ Description update works")

    # Test updating both
    updated_task = update_task(original_id, "New Title", "New Description")
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    print("+ Both title and description update works")

    # Test updating non-existent task
    result = update_task(999, "Fake Title")
    assert result is None
    print("+ Non-existent task update returns None")


def test_delete_task():
    """Test deleting tasks."""
    print("\nTesting Delete Task functionality...")

    # Reset and add tasks for testing
    from src.task_manager import _tasks
    _tasks.clear()

    task1 = create_task("Task 1")
    task2 = create_task("Task 2")
    original_count = len(get_all_tasks())

    # Test successful deletion
    success = delete_task(task1.id)
    assert success == True
    assert len(get_all_tasks()) == original_count - 1
    print("+ Successful deletion works")

    # Test deleting non-existent task
    success = delete_task(999)
    assert success == False
    print("+ Deleting non-existent task returns False")


def test_mark_complete():
    """Test marking tasks as complete."""
    print("\nTesting Mark Complete functionality...")

    # Reset and add a task for testing
    from src.task_manager import _tasks
    _tasks.clear()

    task = create_task("Test Task")
    original_id = task.id
    assert task.completed == False

    # Test toggling to complete
    toggled_task = toggle_task_status(original_id)
    assert toggled_task.completed == True
    print("+ Toggle to complete works")

    # Test toggling back to incomplete
    toggled_task = toggle_task_status(original_id)
    assert toggled_task.completed == False
    print("+ Toggle to incomplete works")

    # Test toggling non-existent task
    result = toggle_task_status(999)
    assert result is None
    print("+ Toggling non-existent task returns None")


def test_validation_functions():
    """Test validation functions."""
    print("\nTesting validation functions...")

    # Test title validation
    assert validate_title("Valid Title") == "Valid Title"
    assert validate_title("  Trimmed Title  ") == "Trimmed Title"
    print("+ Title validation and trimming works")

    try:
        validate_title("")
        assert False, "Should have raised ValueError"
    except ValueError:
        print("+ Empty title validation works")

    try:
        validate_title("a" * 201)
        assert False, "Should have raised ValueError"
    except ValueError:
        print("+ Long title validation works")

    # Test description validation
    assert validate_description("Valid Description") == "Valid Description"
    assert validate_description("  Trimmed Description  ") == "Trimmed Description"
    assert validate_description("") is None
    assert validate_description(None) is None
    print("+ Description validation and trimming works")

    try:
        validate_description("a" * 1001)
        assert False, "Should have raised ValueError"
    except ValueError:
        print("+ Long description validation works")


def run_all_tests():
    """Run all manual tests."""
    print("Starting manual tests for Todo Console App...\n")

    test_validation_functions()
    test_add_task()
    test_view_tasks()
    test_update_task()
    test_delete_task()
    test_mark_complete()

    print("\n+ All manual tests passed!")


if __name__ == "__main__":
    run_all_tests()