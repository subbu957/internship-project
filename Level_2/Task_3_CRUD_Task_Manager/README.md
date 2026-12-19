# CRUD Task Manager

## Project Introduction

This is a simple command-line Task Manager application built with Python for **Level 2 - Task 3** of the Cognifyz Technologies Software Development Internship. It stores tasks in memory using a `Task` class and a Python list, and supports creating, viewing, updating, and deleting tasks through a neat menu interface.

## Project Objective

- Implement full **CRUD** (Create, Read, Update, Delete) functionality using basic Python.
- Practice working with a simple Python class (`Task`), lists, functions, loops, and conditional statements.
- Build a clean, user-friendly terminal interface with basic input validation and clear error messages.

## CRUD Operations

- **Create (`Add Task`):** Prompts for a title and short description, assigns an automatic unique ID, and sets the default status to `Pending`.
- **Read (`View Tasks`):** Lists every task with its ID, title, description, and status, or shows a message when the list is empty.
- **Update (`Update Task`):** Finds a task by ID and lets the user change its title, description, or status (`Pending`, `In Progress`, `Completed`).
- **Delete (`Delete Task`):** Finds a task by ID and asks for confirmation (`y`/`n`) before removing it from the list.

## Technologies Used

- **Python 3** (standard library only; no external libraries or database)

## Features

- Menu-driven terminal interface with an **Exit** option (`5`).
- Unique auto-incrementing task IDs (IDs are never reused even after deleting tasks).
- Input validation for blank task titles, non-numeric IDs, missing task IDs, and invalid menu choices.
- Option to keep existing fields unchanged while updating a task.
- Confirmation prompt before deleting a task.

## How It Works

```mermaid
flowchart TD
    Start["Start main(): initialize empty tasks list and next_id = 1"] --> Menu["display_menu(): show options 1 to 5"]
    Menu --> Choice{"Menu choice"}
    Choice -- "1: Add" --> Add["add_task(): validate title, create Task(Pending), increment next_id"]
    Choice -- "2: View" --> View["view_tasks(): print all tasks or empty message"]
    Choice -- "3: Update" --> FindU{"find_task_by_id()"}
    FindU -- "Not found" --> NotFoundU["Print task not found"]
    FindU -- "Found" --> DoUpdate["Update title, description, and status (1 to 4)"]
    Choice -- "4: Delete" --> FindD{"find_task_by_id()"}
    FindD -- "Not found" --> NotFoundD["Print task not found"]
    FindD -- "Found" --> Confirm{"Confirm delete? (y or n)"}
    Confirm -- "y" --> Remove["tasks.remove(task)"]
    Confirm -- "n" --> Cancel["Cancel deletion"]
    Choice -- "5: Exit" --> Exit["Print Goodbye and exit"]
    Choice -- "Other" --> Invalid["Print invalid choice"]
    Add --> Menu
    View --> Menu
    NotFoundU --> Menu
    DoUpdate --> Menu
    NotFoundD --> Menu
    Remove --> Menu
    Cancel --> Menu
    Invalid --> Menu
```

## How to Run the Program

1. Make sure Python 3 is installed (`python --version`).
2. Open a terminal and navigate to the task directory:

   ```bash
   cd Level_2/Task_3_CRUD_Task_Manager
   ```

3. Run the application:

   ```bash
   python task_manager.py
   ```

## Sample Output

```text
Welcome to the CRUD Task Manager!

=== Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 1

--- Add New Task ---
Enter task title: Learn Python Loops
Enter short description: Practice for and while loops
Task added successfully! (ID: 1, Status: Pending)

=== Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 2

--- Task List ---
ID          : 1
Title       : Learn Python Loops
Description : Practice for and while loops
Status      : Pending
------------------------------

=== Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 3

--- Update Task ---
Enter the task ID to update: 1
Updating Task 1: Learn Python Loops
Enter new title (leave blank to keep current): Master Python Loops
Enter new description (leave blank to keep current): Review nested loops and exercises

Select new status:
1. Pending
2. In Progress
3. Completed
4. Keep current status
Enter status choice (1-4): 3
Task 1 updated successfully!

=== Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 4

--- Delete Task ---
Enter the task ID to delete: 1
Selected Task -> ID: 1, Title: Master Python Loops
Are you sure you want to delete this task? (y/n): y
Task 1 deleted successfully.

=== Task Manager Menu ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
Enter your choice (1-5): 5

Exiting Task Manager. Goodbye!
```
