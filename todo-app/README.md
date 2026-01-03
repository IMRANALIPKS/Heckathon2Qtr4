# Todo Console App

A simple console-based todo application built with Python, following the principles of Spec-Driven Development.

## Features

- Add tasks with titles and optional descriptions
- View all tasks with status indicators
- Update existing tasks
- Delete tasks with confirmation
- Mark tasks as complete/incomplete

## Requirements

- Python 3.13+

## Installation

1. Clone this repository
2. Navigate to the project directory

## Usage

Run the application with:

```bash
python src/main.py
```

Follow the on-screen menu to interact with the application.

## Architecture

The application follows a layered architecture:

- `main.py`: UI and control flow
- `task_manager.py`: Business logic and CRUD operations
- `models.py`: Task data model
- `utils.py`: Validation and utility functions

## Development

This project was built following the specifications in the `specs/` directory. The implementation adheres to the standards defined in `AGENTS.md`.

## License

This project is open source and available under the MIT License.