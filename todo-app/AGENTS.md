# Todo Console App Constitution

## Project Purpose
This is a Phase I console application for managing todo tasks. The application provides basic CRUD operations for tasks in an in-memory storage system, focusing on simplicity, type safety, and clean code architecture.

## Core Principles

### I. Spec-Driven Development
All code must be developed based on clear specifications. No implementation without a corresponding spec. This ensures that features are well-defined before development begins and that all requirements are met.

### II. Simplicity and Readability
Code must be simple, clear, and easy to understand. Favor explicit over implicit, and readable over clever. The application should be approachable for new developers to understand and maintain.

### III. Type Safety
All functions must include type hints. This ensures code correctness, improves maintainability, and reduces runtime errors. Python type hints are mandatory for all function parameters and return values.

### IV. Error Handling
Comprehensive error handling must be implemented throughout the application. All potential error conditions should be anticipated and handled gracefully with appropriate user feedback.

### V. User-Friendly Messages
All user-facing messages must be clear, concise, and helpful. Error messages should guide users toward resolution, and success messages should confirm completed actions.

## Technical Constraints

- Python 3.13+ required
- Standard library only - no external dependencies
- In-memory storage using Python lists
- No database or file persistence
- Console-based user interface

## Task Data Model

The Task structure is defined as follows:

- `id` (int): Auto-incrementing unique identifier
- `title` (str): 1-200 characters, required field
- `description` (str or None): Optional, max 1000 characters
- `completed` (bool): Boolean flag, default False
- `created_at` (datetime): Timestamp when task was created
- `updated_at` (datetime or None): Timestamp when task was last modified, or None if never updated

## Code Standards

- Type hints required on all functions
- Docstrings required for all functions, classes, and modules
- Snake_case naming convention for all functions, variables, and files
- Functions must be under 50 lines of code
- Error messages must be clear and actionable
- Follow PEP 8 style guidelines

## Project Structure

```
src/
├── main.py        # Menu and UI
├── task_manager.py # CRUD operations
├── models.py      # Task dataclass
└── utils.py       # Validation helpers
```

## UI Standards

- Menu format with numbered options (1, 2, 3, etc.)
- Clear prompts and confirmation messages
- Error messages prefixed with "Error: "
- Success messages include checkmark ✓
- Consistent formatting and spacing

## Testing Approach

- Manual testing of all features required
- Test both valid and invalid inputs
- Test edge cases and error conditions
- Verify all CRUD operations work correctly
- Test error handling paths

## Agent Rules

### What agents MUST do:
- Read AGENTS.md first before any development
- Follow all standards and constraints defined in this document
- Include type hints on all functions
- Write comprehensive docstrings
- Validate all inputs before processing
- Handle all possible error conditions
- Maintain consistency with the defined project structure

### What agents MUST NOT do:
- Generate code without following the specifications
- Skip input validation
- Ignore error handling requirements
- Use external dependencies beyond the standard library
- Create functions longer than 50 lines
- Write code without proper type hints

## Governance

This constitution governs all development of the Todo Console App. All code changes must comply with these principles and standards. Amendments to this constitution require explicit approval and documentation of the changes.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-01-01