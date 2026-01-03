---
id: 3
title: task-crud-tasks
stage: tasks
date: 2025-01-01
surface: agent
model: Qwen
feature: task-crud
branch: 1-task-crud
user: user
command: /sp.tasks
labels: ["tasks", "implementation", "todo-app"]
links:
  spec: D:\hackathon2\todo-app\specs\task-crud\spec.md
  ticket: null
  adr: null
  pr: null
files:
 - D:\hackathon2\todo-app\specs\task-crud\tasks.md

tests:
 - null
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

1. **Setup**: Run `.specify/scripts/bash/check-prerequisites.sh --json` from repo root and parse FEATURE_DIR and AVAILABLE_DOCS list. All paths must be absolute. For single quotes in args like "I'm Groot", use escape syntax: e.g 'I'\''m Groot' (or double-quote if possible: "I'm Groot").

2. **Load design documents**: Read from FEATURE_DIR:
   - **Required**: plan.md (tech stack, libraries, structure), spec.md (user stories with priorities)
   - **Optional**: data-model.md (entities), contracts/ (API endpoints), research.md (decisions), quickstart.md (test scenarios)
   - Note: Not all projects have all documents. Generate tasks based on what's available.

3. **Execute task generation workflow**:
   - Load plan.md and extract tech stack, libraries, project structure
   - Load spec.md and extract user stories with their priorities (P1, P2, P3, etc.)
   - If data-model.md exists: Extract entities and map to user stories
   - If contracts/ exists: Map endpoints to user stories
   - If research.md exists: Extract decisions for setup tasks
   - Generate tasks organized by user story (see Task Generation Rules below)
   - Generate dependency graph showing user story completion order
   - Create parallel execution examples per user story
   - Validate task completeness (each user story has all needed tasks, independently testable)

4. **Generate tasks.md**: Use `.specify/templates/tasks-template.md` as structure, fill with:
   - Correct feature name from plan.md
   - Phase 1: Setup tasks (project initialization)
   - Phase 2: Foundational tasks (blocking prerequisites for all user stories)
   - Phase 3+: One phase per user story (in priority order from spec.md)
   - Each phase includes: story goal, independent test criteria, tests (if requested), implementation tasks
   - Final Phase: Polish & cross-cutting concerns
   - All tasks must follow the strict checklist format (see Task Generation Rules below)
   - Clear file paths for each task
   - Dependencies section showing story completion order
   - Parallel execution examples per story
   - Implementation strategy section (MVP first, incremental delivery)

5. **Report**: Output path to generated tasks.md and summary:
   - Total task count
   - Task count per user story
   - Parallel opportunities identified
   - Independent test criteria for each story
   - Suggested MVP scope (typically just User Story 1)
   - Format validation: Confirm ALL tasks follow the checklist format (checkbox, ID, labels, file paths)

Context for task generation: Create a detailed task breakdown for implementing the Todo Console App. Reference: - @AGENTS.md - @specs/features/task-crud.md - @specs/architecture.md ## Task Requirements Create specs/tasks.md with atomic work units. Each task needs: - Task ID (T-001, T-002, etc.) - Title - Description - Implementation steps - Files to create/modify - Acceptance criteria checklist - Dependencies ### Task List **T-001: Setup Project Structure** - Create directories: src/, specs/, specs/features/ - Create empty __init__.py - Create README.md - Setup .gitignore Dependencies: None **T-002: Create Task Model** - Create src/models.py - Define Task dataclass - Add all 6 fields with types - Add to_display_string() method Dependencies: T-001 **T-003: Create Validation Utils** - Create src/utils.py - Implement validate_title() - Implement validate_description() - Implement format_task_display() - Implement get_status_icon() - Implement confirm_action() Dependencies: T-002 **T-004: Create Task Manager** - Create src/task_manager.py - Initialize _tasks list and _next_id - Implement create_task() - Implement get_all_tasks() - Implement get_task_by_id() - Implement update_task() - Implement delete_task() - Implement toggle_task_status() Dependencies: T-002, T-003 **T-005: Create UI - Menu & Loop** - Create src/main.py - Implement display_menu() - Implement get_user_choice() - Implement main() with loop Dependencies: T-004 **T-006: Create UI - Add Task Handler** - Implement handle_add_task() in main.py - Prompt for title - Prompt for description - Call create_task() - Display confirmation Dependencies: T-005 **T-007: Create UI - View Tasks Handler** - Implement handle_view_tasks() in main.py - Get all tasks - Display empty message if needed - Format and display each task Dependencies: T-005 **T-008: Create UI - Update Task Handler** - Implement handle_update_task() in main.py - Prompt for ID - Check task exists - Prompt for new title/description - Call update_task() - Display confirmation Dependencies: T-005 **T-009: Create UI - Delete Task Handler** - Implement handle_delete_task() in main.py - Prompt for ID - Check task exists - Confirm deletion - Call delete_task() - Display confirmation Dependencies: T-005 **T-010: Create UI - Mark Complete Handler** - Implement handle_mark_complete() in main.py - Prompt for ID - Check task exists - Call toggle_task_status() - Display confirmation Dependencies: T-005 **T-011: Add Error Handling** - Add try-except to all handlers - Display user-friendly error messages - Allow retry without crash Dependencies: T-006 through T-010 **T-012: Manual Testing** - Test all 5 features - Test valid inputs - Test invalid inputs - Test edge cases - Fix any bugs found Dependencies: T-011 Format as checklist-style Markdown with clear task dependencies.

The tasks.md should be immediately executable - each task must be specific enough that an LLM can complete it without additional context.

## Response snapshot

I'll create the tasks.md file for the Todo Console App based on the requirements. First, let me run the prerequisite check:

...

## Outcome

- ✅ Impact: Created comprehensive task breakdown for Todo Console App implementation with 71 specific tasks
- 🧪 Tests: No tests created in this phase
- 📁 Files: Created tasks.md with structured phases and dependencies
- 🔁 Next prompts: Ready for implementation with /sp.implement
- 🧠 Reflection: Successfully created detailed task list following required format and organization by user stories

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A