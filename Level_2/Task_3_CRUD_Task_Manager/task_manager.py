class Task:
    """Represents a single task with an ID, title, description, and status."""

    def __init__(self, task_id, title, description, status="Pending"):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = status


def find_task_by_id(tasks, task_id):
    """Search the task list and return the matching Task, or None if not found."""
    for task in tasks:
        if task.task_id == task_id:
            return task
    return None


def get_valid_id(prompt):
    """Prompt until the user enters a valid integer ID."""
    while True:
        user_input = input(prompt).strip()
        try:
            return int(user_input)
        except ValueError:
            print("Invalid input. Please enter a numeric task ID.")


def add_task(tasks, next_id):
    """Create a new task, append it to the list, and return the next available ID."""
    print("\n--- Add New Task ---")

    while True:
        title = input("Enter task title: ").strip()
        if title:
            break
        print("Task title cannot be empty.")

    description = input("Enter short description: ").strip()
    if not description:
        description = "No description"

    new_task = Task(next_id, title, description)
    tasks.append(new_task)
    print(f"Task added successfully! (ID: {new_task.task_id}, Status: {new_task.status})")

    return next_id + 1


def view_tasks(tasks):
    """Display all tasks in the task list."""
    if not tasks:
        print("\nNo tasks found. The task list is empty.")
        return

    print("\n--- Task List ---")
    for task in tasks:
        print(f"ID          : {task.task_id}")
        print(f"Title       : {task.title}")
        print(f"Description : {task.description}")
        print(f"Status      : {task.status}")
        print("-" * 30)


def update_task(tasks):
    """Update an existing task's title, description, or status."""
    if not tasks:
        print("\nNo tasks available to update.")
        return

    print("\n--- Update Task ---")
    task_id = get_valid_id("Enter the task ID to update: ")
    task = find_task_by_id(tasks, task_id)

    if task is None:
        print(f"Task with ID {task_id} does not exist.")
        return

    print(f"Updating Task {task.task_id}: {task.title}")
    new_title = input("Enter new title (leave blank to keep current): ").strip()
    if new_title:
        task.title = new_title

    new_description = input("Enter new description (leave blank to keep current): ").strip()
    if new_description:
        task.description = new_description

    # Let the user choose from fixed status options so values stay consistent
    print("\nSelect new status:")
    print("1. Pending")
    print("2. In Progress")
    print("3. Completed")
    print("4. Keep current status")

    while True:
        status_choice = input("Enter status choice (1-4): ").strip()
        if status_choice == "1":
            task.status = "Pending"
            break
        elif status_choice == "2":
            task.status = "In Progress"
            break
        elif status_choice == "3":
            task.status = "Completed"
            break
        elif status_choice == "4":
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

    print(f"Task {task.task_id} updated successfully!")


def delete_task(tasks):
    """Delete a task after finding it by ID and confirming with the user."""
    if not tasks:
        print("\nNo tasks available to delete.")
        return

    print("\n--- Delete Task ---")
    task_id = get_valid_id("Enter the task ID to delete: ")
    task = find_task_by_id(tasks, task_id)

    if task is None:
        print(f"Task with ID {task_id} does not exist.")
        return

    print(f"Selected Task -> ID: {task.task_id}, Title: {task.title}")
    while True:
        confirm = input("Are you sure you want to delete this task? (y/n): ").strip().lower()
        if confirm == "y" or confirm == "yes":
            tasks.remove(task)
            print(f"Task {task_id} deleted successfully.")
            return
        elif confirm == "n" or confirm == "no":
            print("Delete cancelled.")
            return
        else:
            print("Invalid choice. Please enter 'y' or 'n'.")


def display_menu():
    """Display the main menu options."""
    print("\n=== Task Manager Menu ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")


def main():
    tasks = []
    next_id = 1

    print("Welcome to the CRUD Task Manager!")

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            next_id = add_task(tasks, next_id)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("\nExiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
