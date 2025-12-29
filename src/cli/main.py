"""
Main CLI application for the Todo Console Application.
"""
from typing import Optional
from src.services.task_service import TaskService


class TodoApp:
    """
    Main CLI application class that handles user interaction.
    """
    def __init__(self):
        """Initialize the Todo application with a task service."""
        self.task_service = TaskService()
        self.running = True

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\nTodo Console Application")
        print("========================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print()

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            The user's choice as a string
        """
        try:
            choice = input("Enter your choice (1-7): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled by user.")
            return "7"  # Return exit option

    def get_valid_task_id(self) -> Optional[int]:
        """
        Get a valid task ID from user input with error handling.

        Returns:
            The task ID as an integer, or None if invalid input
        """
        try:
            task_id = int(input("Enter task ID: "))
            return task_id
        except ValueError:
            print("Error: Please enter a valid task ID (number).")
            return None

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Console Application!")
        
        while self.running:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == "1":
                self.handle_add_task()
            elif choice == "2":
                self.handle_view_tasks()
            elif choice == "3":
                self.handle_update_task()
            elif choice == "4":
                self.handle_delete_task()
            elif choice == "5":
                self.handle_mark_complete()
            elif choice == "6":
                self.handle_mark_incomplete()
            elif choice == "7":
                self.handle_exit()
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
    
    def handle_add_task(self):
        """Handle the add task functionality."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        # Add validation to ensure title is not empty when adding tasks (T012)
        if not title:
            print("Error: Task title cannot be empty.")
            return

        description = input("Enter task description (optional): ").strip()
        description = description if description else None

        try:
            task = self.task_service.add_task(title, description)
            # Add confirmation message after successful task addition (T013)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            # Implement error handling for empty title input (T014)
            print(f"Error: {e}")

    def handle_view_tasks(self):
        """Handle the view tasks functionality."""
        print("\n--- View Tasks ---")
        tasks = self.task_service.get_all_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        print(f"{'ID':<3} {'Title':<20} {'Status':<12} {'Description'}")
        print("-" * 60)
        
        for task in tasks:
            status = "Complete" if task.status else "Incomplete"
            description = task.description if task.description else ""
            print(f"{task.id:<3} {task.title[:19]:<20} {status:<12} {description}")

    def handle_update_task(self):
        """Handle the update task functionality."""
        print("\n--- Update Task ---")

        task_id = self.get_valid_task_id()
        if task_id is None:
            return

        # Check if task exists
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        print(f"Current task: {task.title}")

        new_title = input(f"Enter new title (or press Enter to keep '{task.title}'): ").strip()
        if new_title == "":
            new_title = None
        elif not new_title:
            print("Error: Task title cannot be empty.")
            return

        current_description = task.description if task.description else ""
        new_description = input(f"Enter new description (or press Enter to keep '{current_description}'): ").strip()
        if new_description == "":
            new_description = None  # Keep existing description

        try:
            success = self.task_service.update_task(task_id, new_title, new_description)
            if success:
                print("Task updated successfully.")
            else:
                print("Error: Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")

    def handle_delete_task(self):
        """Handle the delete task functionality."""
        print("\n--- Delete Task ---")

        task_id = self.get_valid_task_id()
        if task_id is None:
            return

        # Confirm deletion
        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found.")
            return

        confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("Task deletion cancelled.")
            return

        success = self.task_service.delete_task(task_id)
        if success:
            print("Task deleted successfully.")
        else:
            print("Error: Failed to delete task.")

    def handle_mark_complete(self):
        """Handle marking a task as complete."""
        print("\n--- Mark Task Complete ---")

        task_id = self.get_valid_task_id()
        if task_id is None:
            return

        success = self.task_service.mark_task_complete(task_id)
        if success:
            print("Task marked as complete successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def handle_mark_incomplete(self):
        """Handle marking a task as incomplete."""
        print("\n--- Mark Task Incomplete ---")

        task_id = self.get_valid_task_id()
        if task_id is None:
            return

        success = self.task_service.mark_task_incomplete(task_id)
        if success:
            print("Task marked as incomplete successfully.")
        else:
            print(f"Error: Task with ID {task_id} not found.")

    def handle_exit(self):
        """Handle the exit functionality."""
        print("Thank you for using the Todo Console Application!")
        self.running = False


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()