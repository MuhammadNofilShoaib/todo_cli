# CLI Contract: Todo Console Application

## Application Entry Point
- **Command**: `python src/cli/main.py`
- **Interface**: Interactive menu-driven console application
- **Input**: Text-based user input via stdin
- **Output**: Text-based responses via stdout

## User Actions & Expected Behaviors

### 1. Add Task
- **Input**: Menu selection "1", followed by title (required) and description (optional)
- **Validation**: Title must not be empty
- **Success Response**: Task added with unique ID, confirmation message
- **Error Response**: Error message if title is empty, re-prompt for input

### 2. View Tasks
- **Input**: Menu selection "2"
- **Success Response**: List all tasks with ID, title, description, and status
- **Error Response**: "No tasks found" if list is empty

### 3. Update Task
- **Input**: Menu selection "3", followed by valid task ID, new title (optional), new description (optional)
- **Validation**: Task ID must exist, title must not be empty if provided
- **Success Response**: Task updated, confirmation message
- **Error Response**: Error message if ID doesn't exist or title is empty

### 4. Delete Task
- **Input**: Menu selection "4", followed by valid task ID
- **Validation**: Task ID must exist
- **Success Response**: Task deleted, confirmation message
- **Error Response**: Error message if ID doesn't exist

### 5. Mark Task Complete
- **Input**: Menu selection "5", followed by valid task ID
- **Validation**: Task ID must exist
- **Success Response**: Task status updated to "Complete", confirmation message
- **Error Response**: Error message if ID doesn't exist

### 6. Mark Task Incomplete
- **Input**: Menu selection "6", followed by valid task ID
- **Validation**: Task ID must exist
- **Success Response**: Task status updated to "Incomplete", confirmation message
- **Error Response**: Error message if ID doesn't exist

### 7. Exit
- **Input**: Menu selection "7"
- **Success Response**: Application terminates gracefully

## Error Handling Contract
- Invalid menu selections result in error message and re-prompt
- Invalid task IDs result in error message and return to main menu
- Empty required fields result in error message and re-prompt
- All error messages are user-friendly and actionable

## Data Persistence Contract
- All data exists only in memory during application runtime
- All data is lost when the application exits
- No external storage is used