# Implementation Plan: Task CRUD Operations

**Branch**: `1-task-crud` | **Date**: 2025-01-01 | **Spec**: [link to spec](../specs/task-crud/spec.md)
**Input**: Feature specification from `/specs/task-crud/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a console-based Todo application with full CRUD operations (Create, Read, Update, Delete) and task status management. The application will follow a layered architecture with clear separation of concerns between UI, business logic, data models, and utilities. The system will use in-memory storage with Python data structures and will strictly adhere to the project constitution requirements for type safety, error handling, and user-friendly messaging.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Standard library only
**Storage**: In-memory Python list
**Testing**: Manual testing approach as specified in constitution
**Target Platform**: Console application
**Project Type**: Single console application
**Performance Goals**: Fast response times for CRUD operations (sub-second)
**Constraints**: No external dependencies, in-memory storage only, console UI
**Scale/Scope**: Individual user task management

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Spec-Driven Development: Following the spec created in the previous step
- ✅ Simplicity and Readability: Architecture designed with clear separation of concerns
- ✅ Type Safety: All functions will include type hints as required
- ✅ Error Handling: Comprehensive error handling strategy implemented
- ✅ User-Friendly Messages: UI will follow specified message formats
- ✅ Technical Constraints: Using only standard library, in-memory storage, console UI
- ✅ Code Standards: Following snake_case, type hints, docstrings, and 50-line function limit
- ✅ Project Structure: Following the specified src/ structure

## Project Structure

### Documentation (this feature)

```text
specs/task-crud/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── main.py        # Menu and UI
├── task_manager.py # CRUD operations
├── models.py      # Task dataclass
└── utils.py       # Validation helpers

tests/
└── manual/
    └── test_scenarios.md  # Manual test scenarios
```

**Structure Decision**: Single console application following the layered architecture specified in the requirements with clear separation between UI, business logic, data models, and utilities.

## Phase 0: Research

### Research Tasks

1. **Data Storage Approach**: Research optimal in-memory storage patterns for Python console applications
   - Decision: Use Python list for task storage with auto-incrementing ID
   - Rationale: Simple, efficient for this use case, aligns with constraints
   - Alternatives considered: Dictionary with ID as key, custom data structure

2. **Datetime Handling**: Research proper datetime handling in Python for created_at and updated_at fields
   - Decision: Use datetime.datetime.now() for timestamps
   - Rationale: Standard approach, meets requirements
   - Alternatives considered: time module, third-party libraries (not applicable due to constraints)

3. **Input Validation**: Research best practices for input validation in console applications
   - Decision: Create dedicated validation functions in utils.py
   - Rationale: Separates validation logic, reusable, meets constitution requirements
   - Alternatives considered: Inline validation, external validation libraries (not applicable due to constraints)

## Phase 1: Design & Contracts

### Data Model (data-model.md)

The Task entity will be implemented as a dataclass with the following structure:

- **Task**:
  - `id: int` - Auto-incrementing unique identifier
  - `title: str` - 1-200 characters, required field
  - `description: str | None` - Optional, max 1000 characters
  - `completed: bool` - Boolean flag, default False
  - `created_at: datetime` - Timestamp when task was created
  - `updated_at: datetime | None` - Timestamp when task was last modified, or None if never updated
  - `to_display_string() -> str` - Method to format task for display

### API Contracts (contracts/)

Since this is a console application without external APIs, contracts will be defined as internal function interfaces:

1. **task_manager.py** - Core business logic functions
2. **utils.py** - Validation and utility functions
3. **models.py** - Data model definitions
4. **main.py** - UI and control flow functions

### Quickstart Guide (quickstart.md)

```markdown
# Todo Console App Quickstart

## Prerequisites
- Python 3.13 or higher
- No external dependencies required

## Running the Application
1. Clone the repository
2. Navigate to the project directory
3. Run: `python src/main.py`

## Using the Application
1. The application starts with a menu of options
2. Select an option by entering the corresponding number
3. Follow the prompts to perform task operations
4. Use option 6 to exit the application
```

## Architecture Overview

### System Type
Console application with layered architecture pattern

### Storage
In-memory Python list for task storage with auto-incrementing ID management

### Components
1. UI Layer (main.py) - Handles user interaction
2. Business Logic (task_manager.py) - Core CRUD operations
3. Data Model (models.py) - Task structure and representation
4. Utilities (utils.py) - Validation and helper functions

## Component Breakdown

### Component 1: UI Layer (main.py)

Functions needed:
- `display_menu()` - Show menu options
- `get_user_choice()` - Get and validate user input
- `handle_add_task()` - Add task flow
- `handle_view_tasks()` - Display all tasks
- `handle_update_task()` - Update task flow
- `handle_delete_task()` - Delete task flow
- `handle_mark_complete()` - Toggle status flow
- `main()` - Main program loop

### Component 2: Business Logic (task_manager.py)

Functions needed:
- `create_task(title, description) -> Task`
- `get_all_tasks() -> list[Task]`
- `get_task_by_id(id) -> Task | None`
- `update_task(id, title, description) -> Task`
- `delete_task(id) -> bool`
- `toggle_task_status(id) -> Task`

State:
- `_tasks: list[Task] = []`
- `_next_id: int = 1`

### Component 3: Data Model (models.py)
- Task dataclass with all fields
- `to_display_string()` method

### Component 4: Utilities (utils.py)
- `validate_title(title) -> str`
- `validate_description(desc) -> str | None`
- `format_task_display(task) -> str`
- `get_status_icon(completed) -> str`
- `confirm_action(prompt) -> bool`

## Data Flow

### Add Task:
User input → validate_title() → create_task() → Task object → Add to list → Confirm

### View Tasks:
User input → get_all_tasks() → Format each task → Display

### Update Task:
User input → get_task_by_id() → Validate → update_task() → Confirm

### Delete Task:
User input → get_task_by_id() → Confirm prompt → delete_task() → Confirm

### Mark Complete:
User input → get_task_by_id() → toggle_task_status() → Confirm

## Module Dependencies
models.py (no imports) ↑ utils.py (imports models) ↑ task_manager.py (imports models, utils) ↑ main.py (imports all)

## Error Handling Strategy

- Validation layer raises ValueError
- Business logic returns None for not found
- UI layer catches errors and displays messages
- Allow retry without crashing

## Function Signatures

### task_manager.py

```python
def create_task(title: str, description: str | None = None) -> Task:
    """
    Create a new task.
    
    Args:
        title: Task title (1-200 chars)
        description: Optional description (max 1000 chars)
        
    Returns:
        Created Task object with generated ID and timestamps
        
    Raises:
        ValueError: If title validation fails
    """
    pass

def get_all_tasks() -> list[Task]:
    """
    Get all tasks in the system.
    
    Returns:
        List of all Task objects, or empty list if none exist
    """
    pass

def get_task_by_id(task_id: int) -> Task | None:
    """
    Get a specific task by its ID.
    
    Args:
        task_id: The ID of the task to retrieve
        
    Returns:
        Task object if found, None otherwise
    """
    pass

def update_task(task_id: int, title: str | None = None, description: str | None = None) -> Task | None:
    """
    Update an existing task.
    
    Args:
        task_id: ID of the task to update
        title: New title (if provided)
        description: New description (if provided)
        
    Returns:
        Updated Task object if successful, None if task not found
        
    Raises:
        ValueError: If new title validation fails
    """
    pass

def delete_task(task_id: int) -> bool:
    """
    Delete a task by ID.
    
    Args:
        task_id: ID of the task to delete
        
    Returns:
        True if task was deleted, False if task not found
    """
    pass

def toggle_task_status(task_id: int) -> Task | None:
    """
    Toggle the completion status of a task.
    
    Args:
        task_id: ID of the task to toggle
        
    Returns:
        Updated Task object if successful, None if task not found
    """
    pass
```

### utils.py

```python
def validate_title(title: str) -> str:
    """
    Validate and clean a task title.
    
    Args:
        title: The title to validate
        
    Returns:
        Cleaned title string
        
    Raises:
        ValueError: If title doesn't meet requirements
    """
    pass

def validate_description(description: str | None) -> str | None:
    """
    Validate and clean a task description.
    
    Args:
        description: The description to validate (can be None)
        
    Returns:
        Cleaned description string or None if input was None
        
    Raises:
        ValueError: If description exceeds length limit
    """
    pass

def format_task_display(task: Task) -> str:
    """
    Format a task for display in the console.
    
    Args:
        task: The task to format
        
    Returns:
        Formatted string representation of the task
    """
    pass

def get_status_icon(completed: bool) -> str:
    """
    Get the appropriate icon for a task's completion status.
    
    Args:
        completed: Whether the task is completed
        
    Returns:
        ✓ for completed, ⬜ for pending
    """
    pass

def confirm_action(prompt: str) -> bool:
    """
    Prompt user for confirmation of an action.
    
    Args:
        prompt: The confirmation message to display
        
    Returns:
        True if user confirmed (entered 'y'), False otherwise
    """
    pass
```

### main.py

```python
def display_menu() -> None:
    """
    Display the main menu options to the user.
    """
    pass

def get_user_choice() -> str:
    """
    Get and return the user's menu choice.
    
    Returns:
        The user's input as a string
    """
    pass

def handle_add_task() -> None:
    """
    Handle the task addition flow.
    """
    pass

def handle_view_tasks() -> None:
    """
    Handle displaying all tasks.
    """
    pass

def handle_update_task() -> None:
    """
    Handle the task update flow.
    """
    pass

def handle_delete_task() -> None:
    """
    Handle the task deletion flow.
    """
    pass

def handle_mark_complete() -> None:
    """
    Handle toggling task completion status.
    """
    pass

def main() -> None:
    """
    Main application loop.
    """
    pass
```

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|