---

description: "Task list for Todo Console App implementation"
---

# Tasks: Task CRUD Operations

**Input**: Design documents from `/specs/task-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Create directories: src/, specs/, specs/features/
- [ ] T003 Create empty __init__.py files in src/
- [X] T004 Create README.md with project description
- [X] T005 Setup .gitignore with Python patterns

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Create Task Model in src/models.py
- [X] T007 Define Task dataclass with all 6 fields and types
- [X] T008 Add to_display_string() method to Task class
- [X] T009 Create Validation Utils in src/utils.py
- [X] T010 Implement validate_title() function
- [X] T011 Implement validate_description() function
- [X] T012 Implement format_task_display() function
- [X] T013 Implement get_status_icon() function
- [X] T014 Implement confirm_action() function
- [X] T015 Create Task Manager in src/task_manager.py
- [X] T016 Initialize _tasks list and _next_id in task_manager.py
- [X] T017 Implement create_task() function
- [X] T018 Implement get_all_tasks() function
- [X] T019 Implement get_task_by_id() function
- [X] T020 Implement update_task() function
- [X] T021 Implement delete_task() function
- [X] T022 Implement toggle_task_status() function

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks with title and optional description, with confirmation message

**Independent Test**: Can be fully tested by entering a title and description, and verifying that a new task appears in the task list with a unique ID and creation timestamp

### Implementation for User Story 1

- [X] T023 Create UI - Menu & Loop in src/main.py
- [X] T024 Implement display_menu() function
- [X] T025 Implement get_user_choice() function
- [X] T026 Implement main() function with loop
- [X] T027 Create UI - Add Task Handler in src/main.py
- [X] T028 Implement handle_add_task() function
- [X] T029 Prompt for title in handle_add_task()
- [X] T030 Prompt for description in handle_add_task()
- [X] T031 Call create_task() from handle_add_task()
- [X] T032 Display confirmation message in handle_add_task()

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: Enable users to see all tasks with status (completed/pending) and creation time

**Independent Test**: Can be fully tested by adding multiple tasks and verifying they display correctly with proper status indicators and timestamps

### Implementation for User Story 2

- [X] T033 Create UI - View Tasks Handler in src/main.py
- [X] T034 Implement handle_view_tasks() function
- [X] T035 Get all tasks using get_all_tasks()
- [X] T036 Display empty message if no tasks exist
- [X] T037 Format and display each task with proper format
- [X] T038 Show status icon (✓ for completed, ⬜ for pending)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to update task title and description with confirmation message

**Independent Test**: Can be fully tested by selecting a task ID, providing new title/description, and verifying the task is updated with new values and updated timestamp

### Implementation for User Story 3

- [X] T039 Create UI - Update Task Handler in src/main.py
- [X] T040 Implement handle_update_task() function
- [X] T041 Prompt for task ID in handle_update_task()
- [X] T042 Check if task exists using get_task_by_id()
- [X] T043 Prompt for new title in handle_update_task()
- [X] T044 Prompt for new description in handle_update_task()
- [X] T045 Call update_task() from handle_update_task()
- [X] T046 Display confirmation message in handle_update_task()

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to delete a task by ID with confirmation prompt and error handling for invalid IDs

**Independent Test**: Can be fully tested by selecting a task ID, confirming deletion, and verifying the task is removed from the list

### Implementation for User Story 4

- [X] T047 Create UI - Delete Task Handler in src/main.py
- [X] T048 Implement handle_delete_task() function
- [X] T049 Prompt for task ID in handle_delete_task()
- [X] T050 Check if task exists using get_task_by_id()
- [X] T051 Confirm deletion using confirm_action()
- [X] T052 Call delete_task() from handle_delete_task()
- [X] T053 Display confirmation message in handle_delete_task()

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Complete (Priority: P2)

**Goal**: Enable users to toggle task status and see which status it changed to

**Independent Test**: Can be fully tested by selecting a task ID, toggling its status, and verifying the status change is reflected in the task list

### Implementation for User Story 5

- [X] T054 Create UI - Mark Complete Handler in src/main.py
- [X] T055 Implement handle_mark_complete() function
- [X] T056 Prompt for task ID in handle_mark_complete()
- [X] T057 Check if task exists using get_task_by_id()
- [X] T058 Call toggle_task_status() from handle_mark_complete()
- [X] T059 Display confirmation message with new status in handle_mark_complete()

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T060 Add Error Handling to all handlers
- [X] T061 Add try-except to all handlers
- [X] T062 Display user-friendly error messages
- [X] T063 Allow retry without crash
- [X] T064 Manual Testing of all 5 features
- [X] T065 Test valid inputs for all features
- [X] T066 Test invalid inputs for all features
- [X] T067 Test edge cases for all features
- [X] T068 Fix any bugs found during testing
- [ ] T069 Documentation updates in README.md
- [ ] T070 Code cleanup and refactoring
- [ ] T071 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Models before services (already done in Phase 2)
- Services before UI handlers
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence