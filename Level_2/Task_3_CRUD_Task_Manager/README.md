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
