# Todo Console App Quickstart

## Prerequisites
- Python 3.13 or higher
- No external dependencies required

## Running the Application
1. Clone the repository
2. Navigate to the project directory
3. Run: `python src/main.py`

## Using the Application
1. The application starts with a menu of options:
   ```
   Todo Console App
   1. Add Task
   2. View Tasks
   3. Update Task
   4. Delete Task
   5. Mark Task Complete
   6. Exit
   ```
2. Select an option by entering the corresponding number
3. Follow the prompts to perform task operations
4. Use option 6 to exit the application

## Feature Walkthrough

### Adding a Task
1. Select option 1
2. Enter a title (1-200 characters)
3. Optionally enter a description (up to 1000 characters)
4. The system will confirm with "✓ Task added successfully! [ID: X]"

### Viewing Tasks
1. Select option 2
2. All tasks will be displayed in the format:
   ```
   [ID] STATUS Title (Created: timestamp)
   Description (if present)
   ```
   - STATUS is ✓ for completed tasks, ⬜ for pending tasks

### Updating a Task
1. Select option 3
2. Enter the task ID to update
3. Enter a new title (or press Enter to skip)
4. Enter a new description (or press Enter to skip)
5. The system will confirm with "✓ Task X updated successfully!"

### Deleting a Task
1. Select option 4
2. Enter the task ID to delete
3. Confirm deletion with "y" when prompted
4. The system will confirm with "✓ Task X deleted successfully!"

### Marking Task Complete
1. Select option 5
2. Enter the task ID to toggle
3. The system will confirm the new status with "✓ Task X marked as [status]!"

## Error Handling
- Invalid inputs will show error messages prefixed with "Error: "
- The application will prompt again rather than exit
- Invalid task IDs will result in "Error: Task [ID] not found"

## Development
To modify the application:
1. The UI layer is in `src/main.py`
2. Business logic is in `src/task_manager.py`
3. Data model is in `src/models.py`
4. Utilities are in `src/utils.py`