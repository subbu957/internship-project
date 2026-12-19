# Interactive Website Data Scraper

## Project Overview

This project is an **Interactive Website Data Scraper** developed for **Level 3 - Task 6** of the Cognifyz Technologies Software Development Internship. It fetches live HTML from publicly accessible websites using **Requests**, extracts structured page elements using **BeautifulSoup4**, organizes results with **Pandas**, and displays them inside an interactive **Streamlit** dashboard.

## Objectives

- Fetch live HTML content from user-supplied public website URLs.
- Parse and organize page metadata, headings (`H1`, `H2`, `H3`), paragraphs, hyperlinks, and image URLs.
- Present summary metrics and clean, filterable tables inside a multi-section Streamlit dashboard.
- Export scraped results to CSV files without relying on a database.
- Follow responsible scraping practices by checking `robots.txt`, avoiding authentication/CAPTCHA bypasses, and applying rate limiting.

## Technologies Used

- **Python 3**
- **Requests** (`requests`) — HTTP requests, timeouts, and error handling
- **BeautifulSoup4** (`beautifulsoup4`) — HTML parsing and element extraction
- **Streamlit** (`streamlit`) — Interactive web dashboard UI
- **Pandas** (`pandas`) — Tabular data organization and CSV export

## Project Structure

```text
Level_3/Task6_Web_Scraper/
├── app.py              # Streamlit dashboard UI, sidebar navigation, metrics, and CSV download
├── scraper.py          # URL validation, robots.txt checking, HTML fetching, and BeautifulSoup parsing
├── requirements.txt    # Required Python dependencies
└── README.md           # Project documentation, setup, and test cases
```

## Key Features

- **URL Input & Live Scraping:** Enter any valid public `http://` or `https://` URL and click **Start Scraping**.
- **Summary Metrics:** Displays total headings, total paragraphs, total hyperlinks, and total images at a glance.
- **Separate Dashboard Sections:** Sidebar navigation to view **All Sections** or focus individually on **Headings (H1-H3)**, **Paragraphs**, **Hyperlinks**, **Images**, or **Scraping History**.
- **Interactive Filtering:** Filter headings by level (`H1`/`H2`/`H3`), search paragraphs by keyword, and filter hyperlinks by `Internal` / `External`.
- **CSV Export:** Download a combined CSV of all extracted data or download CSV files for individual sections.
- **Session Scraping History:** Tracks all scraping attempts (successes and errors) during the current session in memory.
- **Clear Results:** Clear displayed results anytime with the **Clear Results** button.
- **Error Handling & Responsible Scraping:**
  - Validates URL syntax before making network calls.
  - Checks `robots.txt` using `urllib.robotparser` and stops if scraping is disallowed.
  - Handles HTTP errors (`404`, `403`, `500`, etc.), connection failures, request timeouts, and non-HTML responses.
  - Enforces a 1-second minimum delay per domain to respect rate limits.

## How It Works

```mermaid
flowchart TD
    UI["User enters URL and clicks Start Scraping (app.py)"] --> Validate["validate_url(): check http or https and hostname"]
    Validate -- "Invalid URL" --> Err["Raise ScraperError, show st.error, and log history"]
    Validate -- "Valid" --> Robots["check_robots_txt(): fetch and check robots.txt"]
    Robots -- "Disallowed or 401/403" --> Err
    Robots -- "Allowed" --> Rate["enforce_rate_limit(): 1s per-domain cooldown"]
    Rate --> Fetch["requests.get(url): check HTTP status and HTML Content-Type"]
    Fetch -- "Timeout, HTTP, or Connection Error" --> Err
    Fetch -- "200 HTML" --> Parse["parse_html() with BeautifulSoup: title, H1-H3, paragraphs, links, images"]
    Parse --> Render["Display metrics, filterable Pandas tables, session history, and CSV download"]
```

## Installation Instructions

1. Ensure **Python 3.10+** is installed (`python --version`).
2. Open a terminal and navigate to the project directory:

   ```bash
   cd Level_3/Task6_Web_Scraper
   ```

3. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   ```

4. Install required packages:

   ```bash
   pip install -r requirements.txt
   ```

## Execution Instructions

From inside `Level_3/Task6_Web_Scraper/`, run:

```bash
streamlit run app.py
```

Streamlit will start a local web server and open the interactive dashboard in your browser (typically at `http://localhost:8501`).

## Test Cases

| # | Test Case | Expected Behavior |
|---|-----------|-------------------|
| 1 | Scrape a valid public page (e.g., `https://example.com`) | Displays website title, summary metrics, separate tables for headings, paragraphs, links, images, and enables CSV export. |
| 2 | Enter an invalid URL (e.g., `not-a-url` or empty input) | Displays an **Invalid URL** error banner without crashing. |
| 3 | Scrape a disallowed path in `robots.txt` | Stops before scraping the page and displays a **Robots.txt Policy** restriction error. |
| 4 | Trigger an HTTP error (e.g., `404 Not Found` or `403 Forbidden`) | Displays an **HTTP Error** banner with the status code and reason. |
| 5 | Trigger a timeout or unreachable domain | Displays a **Request Timeout** or **Connection Error** banner cleanly. |
| 6 | Switch sidebar navigation & use filters | Displays only the selected dashboard section and filters headings/paragraphs/links accurately. |
| 7 | Click **Download All Scraped Data (CSV)** | Downloads a valid UTF-8 `.csv` file containing the extracted website data. |
| 8 | Click **Clear Results** and check **Scraping History** | Clears the current displayed tables while preserving session history entries. |
