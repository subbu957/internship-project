# Cognifyz Technologies — Software Development Internship

This repository contains all six Python projects built for the **Cognifyz Technologies Software Development Internship**, progressing step-by-step from Python fundamentals (**Level 1**) to structured applications (**Level 2**) and persistent storage & interactive web scraping (**Level 3**).

Each task folder includes its own source code, dedicated `README.md`, Mermaid workflow diagram, setup instructions, and sample output.

---

## Quick Summary

| Level | Task | Project Name | Core Concepts & Libraries | Folder |
|-------|------|--------------|---------------------------|--------|
| Level 1 | Task 1 | Number Guessing Game | `random`, `while` loops, `if-elif-else`, input validation | [`Task_1_Text_Based_Game`](./Level_1/Task_1_Text_Based_Game/) |
| Level 1 | Task 2 | Number Pattern Generator | Nested `for` loops, `range()`, modular functions | [`Task_2_Number_Patterns`](./Level_1/Task_2_Number_Patterns/) |
| Level 2 | Task 3 | CRUD Task Manager | `Task` class, lists, in-memory CRUD, confirmation prompts | [`Task_3_CRUD_Task_Manager`](./Level_2/Task_3_CRUD_Task_Manager/) |
| Level 2 | Task 4 | Temperature Converter | Conversion functions, `float` parsing, `try-except` | [`Task_4_Temperature_Converter`](./Level_2/Task_4_Temperature_Converter/) |
| Level 3 | Task 5 | Persistent CRUD Task Manager | File I/O (`open`, `read`, `write`), `tasks.txt`, error handling | [`Task_5_Persistent_CRUD_Task_Manager`](./Level_3/Task_5_Persistent_CRUD_Task_Manager/) |
| Level 3 | Task 6 | Interactive Website Data Scraper | `Requests`, `BeautifulSoup4`, `Pandas`, `Streamlit`, `robots.txt` | [`Task6_Web_Scraper`](./Level_3/Task6_Web_Scraper/) |

---

## Repository Structure

```text
Cognifyz_Internship/
├── Level_1/
│   ├── Task_1_Text_Based_Game/
│   │   ├── game.py
│   │   └── README.md
│   └── Task_2_Number_Patterns/
│       ├── number_patterns.py
│       └── README.md
├── Level_2/
│   ├── Task_3_CRUD_Task_Manager/
│   │   ├── task_manager.py
│   │   └── README.md
│   └── Task_4_Temperature_Converter/
│       ├── temperature_converter.py
│       └── README.md
├── Level_3/
│   ├── Task_5_Persistent_CRUD_Task_Manager/
│   │   ├── task_manager.py
│   │   ├── tasks.txt
│   │   └── README.md
│   └── Task6_Web_Scraper/
│       ├── app.py
│       ├── scraper.py
│       ├── requirements.txt
│       └── README.md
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

## Detailed Project Information

### Level 1

#### 1. Task 1 — Number Guessing Game
- **Folder:** [`Level_1/Task_1_Text_Based_Game/`](./Level_1/Task_1_Text_Based_Game/)
- **Source & Docs:** [`game.py`](./Level_1/Task_1_Text_Based_Game/game.py) | [`README.md`](./Level_1/Task_1_Text_Based_Game/README.md)
- **Objective:** Build an interactive terminal game using basic loops, conditionals, functions, and Python's `random` module.
- **Key Features:**
  - Picks a random secret number between `1` and `100`.
  - Grants up to `7` attempts per round and displays remaining chances.
  - Gives `"Too low!"` and `"Too high!"` hints and reveals the answer if all attempts are used.
  - Validates non-numeric, blank, and out-of-range guesses without wasting an attempt.
  - Supports replaying multiple rounds (`y`/`n`).
- **How to run:**
  ```bash
  python Level_1/Task_1_Text_Based_Game/game.py
  ```

#### 2. Task 2 — Number Pattern Generator
- **Folder:** [`Level_1/Task_2_Number_Patterns/`](./Level_1/Task_2_Number_Patterns/)
- **Source & Docs:** [`number_patterns.py`](./Level_1/Task_2_Number_Patterns/number_patterns.py) | [`README.md`](./Level_1/Task_2_Number_Patterns/README.md)
- **Objective:** Practice nested `for` loops, `range()`, and modular function design through a menu-driven CLI.
- **Key Features:**
  - Generates five patterns: Right Triangle, Inverted Right Triangle, Number Pyramid, Repeated Number Pattern, and Floyd's Triangle.
  - Validates menu selections (`1`–`6`) and requires a positive integer row count.
  - Lets users generate multiple patterns with different row counts before exiting cleanly.
- **How to run:**
  ```bash
  python Level_1/Task_2_Number_Patterns/number_patterns.py
  ```

---

### Level 2

#### 3. Task 3 — CRUD Task Manager
- **Folder:** [`Level_2/Task_3_CRUD_Task_Manager/`](./Level_2/Task_3_CRUD_Task_Manager/)
- **Source & Docs:** [`task_manager.py`](./Level_2/Task_3_CRUD_Task_Manager/task_manager.py) | [`README.md`](./Level_2/Task_3_CRUD_Task_Manager/README.md)
- **Objective:** Implement Create, Read, Update, and Delete (CRUD) operations using a simple `Task` class and Python lists without external storage.
- **Key Features:**
  - **Add:** Creates tasks with auto-incremented unique IDs and default `Pending` status.
  - **View:** Displays formatted task records or an empty-list message.
  - **Update:** Allows updating title, description, or status (`Pending`, `In Progress`, `Completed`) while letting users keep existing values.
  - **Delete:** Confirms (`y`/`n`) before removing a task and handles invalid or missing task IDs cleanly.
- **How to run:**
  ```bash
  python Level_2/Task_3_CRUD_Task_Manager/task_manager.py
  ```

#### 4. Task 4 — Temperature Converter
- **Folder:** [`Level_2/Task_4_Temperature_Converter/`](./Level_2/Task_4_Temperature_Converter/)
- **Source & Docs:** [`temperature_converter.py`](./Level_2/Task_4_Temperature_Converter/temperature_converter.py) | [`README.md`](./Level_2/Task_4_Temperature_Converter/README.md)
- **Objective:** Build a repeatable unit conversion utility using clean helper functions and exception handling.
- **Key Features:**
  - Converts Celsius to Fahrenheit (`(C * 9 / 5) + 32`) and Fahrenheit to Celsius (`(F - 32) * 5 / 9`).
  - Accepts integers, decimals, and negative values.
  - Displays results formatted to two decimal places (`:.2f`).
  - Handles invalid menu inputs and non-numeric temperature strings with `try-except ValueError`.
- **How to run:**
  ```bash
  python Level_2/Task_4_Temperature_Converter/temperature_converter.py
  ```

---

### Level 3

#### 5. Task 5 — Persistent CRUD Task Manager (File I/O)
- **Folder:** [`Level_3/Task_5_Persistent_CRUD_Task_Manager/`](./Level_3/Task_5_Persistent_CRUD_Task_Manager/)
- **Source & Docs:** [`task_manager.py`](./Level_3/Task_5_Persistent_CRUD_Task_Manager/task_manager.py) | [`tasks.txt`](./Level_3/Task_5_Persistent_CRUD_Task_Manager/tasks.txt) | [`README.md`](./Level_3/Task_5_Persistent_CRUD_Task_Manager/README.md)
- **Objective:** Upgrade Task 3 with permanent text-file persistence using Python File I/O (`open()`, `read()`, `write()`).
- **Key Features:**
  - Automatically loads existing tasks from `tasks.txt` on startup.
  - Automatically saves changes to `tasks.txt` on every Add, Update, and Delete and displays confirmation.
  - Preserves unique task IDs across program restarts (`max(existing IDs) + 1`).
  - Safely handles `FileNotFoundError`, empty files, malformed/duplicate lines, and `PermissionError`.
- **How to run:**
  ```bash
  python Level_3/Task_5_Persistent_CRUD_Task_Manager/task_manager.py
  ```

#### 6. Task 6 — Interactive Website Data Scraper
- **Folder:** [`Level_3/Task6_Web_Scraper/`](./Level_3/Task6_Web_Scraper/)
- **Source & Docs:** [`app.py`](./Level_3/Task6_Web_Scraper/app.py) | [`scraper.py`](./Level_3/Task6_Web_Scraper/scraper.py) | [`requirements.txt`](./Level_3/Task6_Web_Scraper/requirements.txt) | [`README.md`](./Level_3/Task6_Web_Scraper/README.md)
- **Objective:** Fetch live HTML from publicly accessible websites and present structured insights in an interactive web dashboard.
- **Key Features:**
  - **Live Scraping:** Validates `http`/`https` URLs, checks `robots.txt` (`urllib.robotparser`), applies per-domain rate limiting (`1.0s`), fetches HTML via `Requests`, and parses content with `BeautifulSoup4`.
  - **Extracted Data:** Website title, `H1`–`H3` headings, non-empty paragraphs with word counts, resolved hyperlinks (`Internal`/`External`), and image URLs with alt text.
  - **Interactive Dashboard:** Sidebar navigation across sections, summary metrics (`st.metric`), filterable/searchable `Pandas` DataFrames, session scraping history, **Clear Results**, and full/per-section CSV download buttons.
  - **Error Handling:** Clean UI feedback for invalid URLs, `robots.txt` restrictions, HTTP errors, connection errors, timeouts, and non-HTML content.
- **How to run:**
  ```bash
  cd Level_3/Task6_Web_Scraper
  pip install -r requirements.txt
  streamlit run app.py
  ```

---

## Setup & Prerequisites

1. **Clone the repository:**
   ```bash
   git clone https://github.com/subbu957/internship-project.git
   cd internship-project
   ```
2. **Python version:** Python **3.10+** (tested on **Python 3.13.1**).
   - **Tasks 1–5** require only the Python standard library.
   - **Task 6** requires packages listed in [`Level_3/Task6_Web_Scraper/requirements.txt`](./Level_3/Task6_Web_Scraper/requirements.txt) (`requests`, `beautifulsoup4`, `streamlit`, `pandas`).
