# Tasks: Todo Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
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

- [x] T001 Create project structure per implementation plan with src/models/, src/services/, src/cli/ directories
- [x] T002 Create requirements.txt file with Python 3.13+ compatibility
- [x] T003 [P] Create __init__.py files in src/, src/models/, src/services/, and src/cli/ directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Task model in src/models/task.py with id, title, description, and status attributes
- [x] T005 [P] Create TaskService in src/services/task_service.py with in-memory storage implementation
- [x] T006 [P] Create basic CLI menu structure in src/cli/main.py with menu display functionality
- [x] T007 Implement input validation utilities for handling user input and error messages
- [x] T008 Create task storage mechanism using Python list as per research decisions

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with title and description

**Independent Test**: Can be fully tested by starting the application, adding a new task with a title and description, and verifying that the task appears in the task list.

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement add_task method in TaskService to create new tasks with validation
- [x] T010 [P] [US1] Create add_task function in CLI layer to handle user input for adding tasks
- [x] T011 [US1] Integrate add task functionality with main menu (option 1)
- [x] T012 [US1] Add validation to ensure title is not empty when adding tasks
- [x] T013 [US1] Add confirmation message after successful task addition
- [x] T014 [US1] Implement error handling for empty title input

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Allow users to view all their tasks with ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding several tasks and then viewing the task list to confirm all tasks are displayed with correct information.

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement get_all_tasks method in TaskService to retrieve all tasks
- [x] T016 [P] [US2] Create view_tasks function in CLI layer to display tasks in formatted list
- [x] T017 [US2] Integrate view tasks functionality with main menu (option 2)
- [x] T018 [US2] Add special handling for empty task list with appropriate message
- [x] T019 [US2] Format task display with ID, title, description, and status clearly shown

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P2)

**Goal**: Allow users to update the details of an existing task (title and description)

**Independent Test**: Can be fully tested by adding a task, updating its details, and verifying that the changes are reflected when viewing the task list.

### Implementation for User Story 3

- [x] T020 [P] [US3] Implement update_task method in TaskService to modify existing tasks
- [x] T021 [P] [US3] Create update_task function in CLI layer to handle user input for updating tasks
- [x] T022 [US3] Integrate update task functionality with main menu (option 3)
- [x] T023 [US3] Add validation to ensure title is not empty when updating tasks
- [x] T024 [US3] Add error handling for invalid task IDs during update
- [x] T025 [US3] Add confirmation message after successful task update

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Allow users to delete tasks that they no longer need

**Independent Test**: Can be fully tested by adding tasks, deleting one of them, and verifying that it no longer appears in the task list.

### Implementation for User Story 4

- [x] T026 [P] [US4] Implement delete_task method in TaskService to remove tasks
- [x] T027 [P] [US4] Create delete_task function in CLI layer to handle task deletion
- [x] T028 [US4] Integrate delete task functionality with main menu (option 4)
- [x] T029 [US4] Add confirmation prompt before deleting tasks
- [x] T030 [US4] Add error handling for invalid task IDs during deletion
- [x] T031 [US4] Add confirmation message after successful task deletion

**Checkpoint**: At this point, User Stories 1, 2, 3, AND 4 should all work independently

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Allow users to mark tasks as complete or incomplete to track their progress

**Independent Test**: Can be fully tested by adding a task, marking it as complete, and verifying that the completion status is updated when viewing the task list.

### Implementation for User Story 5

- [x] T032 [P] [US5] Implement mark_task_complete and mark_task_incomplete methods in TaskService
- [x] T033 [P] [US5] Create mark_complete and mark_incomplete functions in CLI layer
- [x] T034 [US5] Integrate mark complete functionality with main menu (option 5)
- [x] T035 [US5] Integrate mark incomplete functionality with main menu (option 6)
- [x] T036 [US5] Add error handling for invalid task IDs during status changes
- [x] T037 [US5] Add confirmation messages after successful status changes

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T038 [P] Add comprehensive error handling for all edge cases identified in spec
- [x] T039 [P] Implement input validation for all user inputs across all functions
- [x] T040 [P] Add proper menu navigation and exit functionality (option 7)
- [x] T041 [P] Add user-friendly error messages for all error scenarios
- [x] T042 [P] Add input sanitization to prevent potential issues
- [x] T043 [P] Review and refine UI/UX for consistency across all operations
- [x] T044 Run quickstart.md validation to ensure all functionality works as expected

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for testing
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for testing
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for testing

### Within Each User Story

- Models before services
- Services before endpoints/cli functions
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Implement add_task method in TaskService to create new tasks with validation"
Task: "Create add_task function in CLI layer to handle user input for adding tasks"
```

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
- Verify functionality works as expected after each task or logical group
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence