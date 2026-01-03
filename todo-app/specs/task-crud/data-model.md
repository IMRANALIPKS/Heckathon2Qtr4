# Data Model: Task CRUD Operations

## Task Entity

The Task entity represents a single todo item in the system with the following attributes:

### Attributes

- **id** (`int`): Auto-incrementing unique identifier
  - Generated automatically when task is created
  - Never changes once assigned
  - Used to identify and access specific tasks

- **title** (`str`): Task title (1-200 characters)
  - Required field
  - Cannot be empty or None
  - Whitespace is trimmed during validation

- **description** (`str | None`): Optional task description (max 1000 characters)
  - Optional field that can be None
  - If provided, must be between 1 and 1000 characters
  - Whitespace is trimmed during validation

- **completed** (`bool`): Completion status
  - Boolean flag indicating whether the task is completed
  - Defaults to False when task is created
  - Can be toggled between True and False

- **created_at** (`datetime`): Timestamp when task was created
  - Automatically set to current time when task is created
  - Never changes once set

- **updated_at** (`datetime | None`): Timestamp when task was last modified
  - Set to current time when task is updated
  - Initially None for new tasks
  - Remains None if task is never modified

### Methods

- **to_display_string()** -> `str`
  - Returns a formatted string representation of the task for display purposes
  - Format: "[ID] STATUS Title (Created: timestamp)"
  - STATUS is ✓ for completed tasks, ⬜ for pending tasks
  - Includes description below if present

## State Management

The application maintains its state in memory using:

- `_tasks`: A list of Task objects
- `_next_id`: An integer counter for generating unique IDs

## Validation Rules

### Title Validation
- Required (cannot be empty)
- 1-200 characters in length
- Whitespace is trimmed
- Error message: "Error: Title must be 1-200 characters"

### Description Validation
- Optional (can be None)
- Max 1000 characters if provided
- Empty string becomes None
- Error message: "Error: Description cannot exceed 1000 characters"

### Task ID Validation
- Must be positive integer
- Must exist in the task list
- Error message: "Error: Task [ID] not found"

## Relationships

The Task entity is self-contained and does not have relationships with other entities in this Phase I implementation.