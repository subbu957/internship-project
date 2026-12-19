import os

# Store tasks.txt in the same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS_FILE = os.path.join(BASE_DIR, "tasks.txt")
VALID_STATUSES = ("Pending", "In Progress", "Completed")


class Task:
    """Represents a single task with an ID, title, description, and status."""

    def __init__(self, task_id, title, description, status="Pending"):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = status


def load_tasks(filename=TASKS_FILE):
    """Load saved tasks from tasks.txt and return (tasks_list, next_id)."""
    tasks = []
    seen_ids = set()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print("No saved tasks file found. Starting with an empty task list.")
        return tasks, 1
    except PermissionError:
        print(f"Permission denied: Cannot read '{filename}'. Starting with an empty task list.")
        return tasks, 1
    except OSError as error:
        print(f"Error reading '{filename}': {error}")
        return tasks, 1

    if not content.strip():
        print("Saved tasks file is empty. Starting with an empty task list.")
        return tasks, 1

    lines = content.splitlines()
    for line_number, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue

        parts = stripped.split("|")
        if len(parts) != 4:
            print(f"Warning: Skipping invalid task data on line {line_number}.")
            continue

        raw_id, title, description, status = parts

        try:
            task_id = int(raw_id)
        except ValueError:
            print(f"Warning: Invalid task ID on line {line_number}. Skipping.")
            continue

        if task_id <= 0 or task_id in seen_ids:
            print(f"Warning: Duplicate or invalid task ID ({task_id}) on line {line_number}. Skipping.")
            continue

        if not title or status not in VALID_STATUSES:
            print(f"Warning: Invalid title or status on line {line_number}. Skipping.")
            continue

        if not description:
            description = "No description"

        tasks.append(Task(task_id, title, description, status))
        seen_ids.add(task_id)

    next_id = max(seen_ids) + 1 if seen_ids else 1
    print(f"Loaded {len(tasks)} task(s) from tasks.txt.")
    return tasks, next_id


def save_tasks(tasks, filename=TASKS_FILE):
    """Write all tasks to tasks.txt and return True if successful."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for task in tasks:
                line = f"{task.task_id}|{task.title}|{task.description}|{task.status}\n"
                file.write(line)
        print("Tasks saved successfully to tasks.txt.")
        return True
    except PermissionError:
        print(f"Error: Permission denied when trying to write to '{filename}'.")
        return False
    except OSError as error:
        print(f"Error saving tasks to '{filename}': {error}")
        return False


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


def get_clean_text(prompt, allow_empty=False):
    """Prompt for text input and prevent using '|' so file formatting stays valid."""
    while True:
        text = input(prompt).strip()
        if "|" in text:
            print("Please avoid using the '|' character.")
            continue
        if not text and not allow_empty:
            print("This field cannot be empty.")
            continue
        return text


def add_task(tasks, next_id, filename=TASKS_FILE):
    """Create a new task, save to file, and return the next unique ID."""
    print("\n--- Add New Task ---")

    title = get_clean_text("Enter task title: ", allow_empty=False)
    description = get_clean_text("Enter short description: ", allow_empty=True)
    if not description:
        description = "No description"

    new_task = Task(next_id, title, description)
    tasks.append(new_task)
    print(f"Task added successfully! (ID: {new_task.task_id}, Status: {new_task.status})")

    save_tasks(tasks, filename)
    return next_id + 1


def view_tasks(tasks):
    """Display all tasks currently in the task list."""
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


def update_task(tasks, filename=TASKS_FILE):
    """Update an existing task's title, description, or status, then save to file."""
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
    new_title = get_clean_text(
        "Enter new title (leave blank to keep current): ", allow_empty=True
    )
    if new_title:
        task.title = new_title

    new_description = get_clean_text(
        "Enter new description (leave blank to keep current): ", allow_empty=True
    )
    if new_description:
        task.description = new_description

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
    save_tasks(tasks, filename)


def delete_task(tasks, filename=TASKS_FILE):
    """Delete a task after confirmation and save the updated list to file."""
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
            save_tasks(tasks, filename)
            return
        elif confirm == "n" or confirm == "no":
            print("Delete cancelled.")
            return
        else:
            print("Invalid choice. Please enter 'y' or 'n'.")


def display_menu():
    """Display the main menu options."""
    print("\n=== Persistent Task Manager Menu ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")


def main():
    print("Welcome to the Persistent CRUD Task Manager!")
    tasks, next_id = load_tasks()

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
