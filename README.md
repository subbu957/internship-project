# Cognifyz Technologies — Software Development Internship

This repository contains all six Python tasks completed for the **Cognifyz Technologies Software Development Internship**, organized across **Level 1**, **Level 2**, and **Level 3**.

---

## Repository Structure

```text
Cognifyz_Internship/
├── Level_1/
│   ├── Task_1_Text_Based_Game/
│   └── Task_2_Number_Patterns/
├── Level_2/
│   ├── Task_3_CRUD_Task_Manager/
│   └── Task_4_Temperature_Converter/
├── Level_3/
│   ├── Task_5_Persistent_CRUD_Task_Manager/
│   └── Task6_Web_Scraper/
├── .gitignore
└── README.md
```

---

## Internship Architecture Overview

```mermaid
flowchart LR
    subgraph L1["Level 1: Core Python Logic"]
        T1["Task 1: Number Guessing Game (random, while, if-elif-else)"]
        T2["Task 2: Number Pattern Generator (nested for loops, functions)"]
    end

    subgraph L2["Level 2: Structured Programs"]
        T3["Task 3: CRUD Task Manager (Task class, lists, menu CRUD)"]
        T4["Task 4: Temperature Converter (math functions, float try-except)"]
    end

    subgraph L3["Level 3: Persistence & Web Apps"]
        T5["Task 5: Persistent Task Manager (upgrades Task 3 with tasks.txt File I/O)"]
        T6["Task 6: Interactive Web Scraper (Requests, BeautifulSoup4, Pandas, Streamlit)"]
    end

    T1 --> T2 --> T3 --> T4 --> T5 --> T6
```

---

## Tasks Overview

### Level 1

#### 1. Task 1 — Number Guessing Game
- **Folder:** [`Level_1/Task_1_Text_Based_Game/`](./Level_1/Task_1_Text_Based_Game/)
- **Overview:** A simple console game that generates a random number between `1` and `100`, gives the player up to `7` attempts with `"Too low!"` / `"Too high!"` hints, validates invalid inputs, reveals the number if chances run out, and asks to play again.
- **How to run:**
  ```bash
  python Level_1/Task_1_Text_Based_Game/game.py
  ```

#### 2. Task 2 — Number Pattern Generator
- **Folder:** [`Level_1/Task_2_Number_Patterns/`](./Level_1/Task_2_Number_Patterns/)
- **Overview:** A menu-driven program using nested `for` loops and functions to generate five classic number patterns (Right Triangle, Inverted Right Triangle, Number Pyramid, Repeated Number Pattern, and Floyd's Triangle) for any positive row count.
- **How to run:**
  ```bash
  python Level_1/Task_2_Number_Patterns/number_patterns.py
  ```

---

### Level 2

#### 3. Task 3 — CRUD Task Manager
- **Folder:** [`Level_2/Task_3_CRUD_Task_Manager/`](./Level_2/Task_3_CRUD_Task_Manager/)
- **Overview:** An in-memory console task manager built with a `Task` class and Python lists supporting Add, View, Update (title, description, status), and Delete (with confirmation) operations along with unique IDs and input validation.
- **How to run:**
  ```bash
  python Level_2/Task_3_CRUD_Task_Manager/task_manager.py
  ```

#### 4. Task 4 — Temperature Converter
- **Folder:** [`Level_2/Task_4_Temperature_Converter/`](./Level_2/Task_4_Temperature_Converter/)
- **Overview:** A menu-driven converter between Celsius and Fahrenheit accepting both integer and decimal inputs, validating inputs with `try-except`, and displaying converted temperatures rounded to two decimal places.
- **How to run:**
  ```bash
  python Level_2/Task_4_Temperature_Converter/temperature_converter.py
  ```

---

### Level 3

#### 5. Task 5 — Persistent CRUD Task Manager (File I/O)
- **Folder:** [`Level_3/Task_5_Persistent_CRUD_Task_Manager/`](./Level_3/Task_5_Persistent_CRUD_Task_Manager/)
- **Overview:** Upgrades the CRUD Task Manager with permanent text-file storage (`tasks.txt`) using Python File I/O. Tasks load automatically on startup, auto-save on every add, update, or delete, preserve unique IDs across restarts, and handle missing, empty, invalid, or permission-restricted files safely.
- **How to run:**
  ```bash
  python Level_3/Task_5_Persistent_CRUD_Task_Manager/task_manager.py
  ```

#### 6. Task 6 — Interactive Website Data Scraper
- **Folder:** [`Level_3/Task6_Web_Scraper/`](./Level_3/Task6_Web_Scraper/)
- **Overview:** A Streamlit web dashboard using **Requests**, **BeautifulSoup4**, and **Pandas** to fetch live HTML from publicly accessible URLs and extract website title, headings (`H1`–`H3`), paragraphs, hyperlinks, and image URLs. Includes summary metrics, sidebar navigation, filterable tables, CSV export, session scraping history, error handling, and `robots.txt` / rate-limit compliance.
- **How to run:**
  ```bash
  cd Level_3/Task6_Web_Scraper
  pip install -r requirements.txt
  streamlit run app.py
  ```

---

## Requirements

- **Python 3.10+** (Tasks 1–5 use only the Python standard library)
- **Task 6 dependencies:** listed in [`Level_3/Task6_Web_Scraper/requirements.txt`](./Level_3/Task6_Web_Scraper/requirements.txt) (`requests`, `beautifulsoup4`, `streamlit`, `pandas`)
