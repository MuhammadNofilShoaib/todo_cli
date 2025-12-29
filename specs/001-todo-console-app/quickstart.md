# Quickstart Guide: Todo Console Application

## Running the Application

1. Ensure Python 3.13+ is installed on your system
2. Navigate to the project root directory
3. Run the application with the following command:
   ```bash
   python src/cli/main.py
   ```

## Using the Application

When you start the application, you'll see a menu with the following options:

```
Todo Console Application
========================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
```

### Adding a Task
1. Select option `1` from the menu
2. Enter the task title when prompted
3. Optionally enter a task description when prompted
4. The task will be added with a unique ID and "Incomplete" status

### Viewing Tasks
1. Select option `2` from the menu
2. All tasks will be displayed with their ID, title, description, and status
3. If no tasks exist, you'll see a message indicating this

### Updating a Task
1. Select option `3` from the menu
2. Enter the ID of the task you want to update
3. Enter the new title (or press Enter to keep the current title)
4. Enter the new description (or press Enter to keep the current description)

### Deleting a Task
1. Select option `4` from the menu
2. Enter the ID of the task you want to delete
3. Confirm the deletion when prompted
4. The task will be removed from the list

### Marking a Task Complete
1. Select option `5` from the menu
2. Enter the ID of the task you want to mark as complete
3. The task status will be updated to "Complete"

### Marking a Task Incomplete
1. Select option `6` from the menu
2. Enter the ID of the task you want to mark as incomplete
3. The task status will be updated to "Incomplete"

### Exiting the Application
1. Select option `7` from the menu
2. The application will close and all data will be lost (as it's in-memory only)

## Error Handling

- If you enter an invalid menu option, you'll receive an error message and be prompted again
- If you enter an invalid task ID, you'll receive an error message
- If you enter an empty title when adding or updating a task, you'll be prompted again