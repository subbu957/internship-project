# Persistent CRUD Task Manager (File I/O)

## Project Introduction

This project upgrades the **Level 2 - Task 3 CRUD Task Manager** into a persistent command-line application for **Level 3 - Task 5** of the Cognifyz Technologies Software Development Internship. All tasks are stored permanently in a plain text file (`tasks.txt`) using Python File I/O so tasks remain saved even after closing and restarting the program.

## Objective

- Upgrade the existing CRUD Task Manager without removing any existing functionality.
- Store and retrieve task records permanently using `open()`, `read()`, and `write()`.
- Handle real-world file errors cleanly (`FileNotFoundError`, empty files, invalid task data, and `PermissionError`).
- Keep task IDs unique across sessions.

## Features

- **Full CRUD Support:** Add, View, Update, and Delete tasks, plus a clean Exit option.
- **Automatic Startup Load:** Reads saved tasks from `tasks.txt` automatically when the program starts.
- **Automatic Save:** Saves changes to `tasks.txt` immediately after adding, updating, or deleting a task and shows a confirmation message.
- **Unique Task IDs:** Computes the next available ID from existing IDs so IDs never collide.
- **Error Handling & Validation:**
  - Handles missing `tasks.txt` on first run.
  - Handles an empty `tasks.txt` file gracefully.
  - Skips malformed, duplicate, or invalid task lines without crashing.
  - Catches `PermissionError` and general file `OSError` issues.
  - Validates menu choices, numeric IDs, blank titles, and prevents `|` inside text fields so file records stay intact.

## File Format (`tasks.txt`)

Each task is stored on its own line using `|` as a separator:

```text
1|Complete Task 5|Add file persistence using tasks.txt|Pending
2|Review Python Notes|Practice file handling and exceptions|Completed
```

`tasks.txt` is automatically created in the same folder as `task_manager.py` the first time a task is saved.

## How It Works

```mermaid
flowchart TD
    Start["Start main()"] --> Load["load_tasks(): read tasks.txt"]
    Load --> LoadCheck{"File status"}
    LoadCheck -- "Missing, empty, or permission error" --> Empty["Start with empty list and next_id = 1"]
    LoadCheck -- "Valid lines" --> Parse["Parse id, title, description, status and set next_id = max(id) + 1"]
    Empty --> Menu["display_menu(): options 1 to 5"]
    Parse --> Menu
    Menu --> Action{"User choice"}
    Action -- "1: Add" --> Add["add_task() saves tasks.txt"] --> Menu
    Action -- "2: View" --> View["view_tasks() displays tasks"] --> Menu
    Action -- "3: Update" --> Update["update_task() saves tasks.txt"] --> Menu
    Action -- "4: Delete" --> Delete["delete_task() after confirm saves tasks.txt"] --> Menu
    Action -- "5: Exit" --> End["Exit cleanly"]
```

## How to Run the Program

### Option 1: Using the Terminal

1. Make sure Python 3 is installed (`python --version`).
2. Navigate to the Task 5 folder:

   ```bash
   cd Level_3/Task_5_Persistent_CRUD_Task_Manager
   ```

3. Run the script:

   ```bash
   python task_manager.py
   ```

### Option 2: Using VS Code

1. Open the `Cognifyz_Internship` folder in VS Code.
2. Open `Level_3/Task_5_Persistent_CRUD_Task_Manager/task_manager.py`.
3. Click the **Run Python File** (play) button in the top-right corner, or run `python Level_3/Task_5_Persistent_CRUD_Task_Manager/task_manager.py` in the VS Code integrated terminal.

## Sample Output

**First Run (adding a task):**

```text
Welcome to the Persistent CRUD Task Manager!
No saved tasks file found. Starting with an empty task list.

=== Persistent Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 1

--- Add New Task ---
Enter task title: Complete Internship Task 5
Enter short description: Save tasks to tasks.txt
Task added successfully! (ID: 1, Status: Pending)
Tasks saved successfully to tasks.txt.

=== Persistent Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 5

Exiting Task Manager. Goodbye!
```

**Second Run (after restarting the program):**

```text
Welcome to the Persistent CRUD Task Manager!
Loaded 1 task(s) from tasks.txt.

=== Persistent Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 2

--- Task List ---
ID          : 1
Title       : Complete Internship Task 5
Description : Save tasks to tasks.txt
Status      : Pending
------------------------------
```
