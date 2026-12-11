# Task 6: Interactive Web Scraping

**Cognifyz Technologies Software Development Internship**<br>
*Level 3 – Advanced*

---

## 📌 Project Description

The **Interactive Book Scraper** is a modular, menu-driven Python web scraping application built for the Cognifyz Technologies Software Development Internship. It scrapes live book catalog data from [Books to Scrape](https://books.toscrape.com/), displays formatted results in the terminal using **Pandas**, supports interactive searching, rating filtering, and summary statistics, and exports deduplicated records to a UTF-8 CSV file (`data/books.csv`).

---

## 🎯 Objectives

- Fetch and parse multi-page HTML cleanly using **Requests** and **BeautifulSoup4**.
- Extract structured book attributes: **Title**, **Price**, **Availability**, **Star Rating**, and **Product URL**.
- Support configurable pagination with polite request delays and timeout protection.
- Build an interactive, input-validated CLI menu using **Pandas** DataFrames.
- Handle HTTP errors, network/connection issues, empty pages, and missing HTML elements gracefully without losing previously scraped data.
- Validate core parsing, pagination, deduplication, error handling, and CSV export logic using automated `unittest` mocks.

---

## ✨ Features

- **Multi-Page Scraping with Pagination (`scraper.py`):**
  - Follows `<li class="next">` pagination links automatically up to a user-selected page limit (`1–50`).
  - Resolves relative catalog links safely with `urllib.parse.urljoin()`.
  - Enforces a `10`-second request timeout and a `0.5`-second delay between page requests.
  - Prevents duplicate records both within a scrape session and across merges.
- **Interactive Menu (`main.py`):**
  1. **Scrape books** (prompts for `1–50` pages and merges new unique records safely)
  2. **View scraped books** (neatly formatted Pandas table)
  3. **Search books by title** (case-insensitive keyword search)
  4. **Filter books by rating** (`1` to `5` stars)
  5. **Export data to CSV** (saves to `data/books.csv` while preserving existing non-duplicate rows)
  6. **View scraping statistics** (total count, average/min/max price, average rating, rating breakdown, and availability counts)
  7. **Exit**
- **Defensive Error & Data Protection:**
  - Refuses operations `2–6` cleanly when no scraped data is available.
  - Validates menu choices, page counts, search keywords, and star ratings.
  - Preserves existing scraped data in memory and refuses to overwrite `data/books.csv` after failed scraping operations.

---

## 🛠️ Technologies Used

- **Python 3.8+** (verified on Python 3.13)
- **Requests** (`>=2.31.0`) — HTTP requests, timeouts, and status checks
- **BeautifulSoup4** (`>=4.12.0`) — HTML parsing (`html.parser`)
- **Pandas** (`>=2.0.0`) — Terminal DataFrame formatting and summary statistics
- **CSV / `unittest` / `urllib.parse`** — Built-in Python standard library

---

## 📁 Project Folder Structure

```text
Level-3-Advanced/Task-6-Interactive-Web-Scraping/
├── main.py                                    # Interactive CLI menu and Pandas presentation
├── scraper.py                                 # Requests/BeautifulSoup scraper and CSV exporter
├── requirements.txt                           # Project dependencies
├── README.md                                  # Project documentation
├── data/
│   ├── .gitkeep
│   └── books.csv                              # Exported UTF-8 book dataset
├── screenshots/
│   ├── .gitkeep
│   └── task-6-interactive-web-scraping.png    # Genuine terminal execution screenshot
└── tests/
    └── test_scraper.py                        # Automated unit tests with mocked HTTP
```

---

## 🚀 Installation Instructions

1. Clone the repository and navigate to the repository root:
   ```bash
   git clone https://github.com/chakriburidi237-crypto/Cognifyz-Software-Development.git
   cd Cognifyz-Software-Development
   ```
2. Install required dependencies:
   ```bash
   pip install -r Level-3-Advanced/Task-6-Interactive-Web-Scraping/requirements.txt
   ```

---

## 💻 Execution Instructions

**From the repository root:**
```bash
python Level-3-Advanced/Task-6-Interactive-Web-Scraping/main.py
```

**From inside the Task 6 folder:**
```bash
cd Level-3-Advanced/Task-6-Interactive-Web-Scraping
python main.py
```

---

## 🖥️ Sample Application Output

```text
=== Welcome to the Interactive Book Scraper ===
Target Website: https://books.toscrape.com/

--- Menu ---
1. Scrape books
2. View scraped books
3. Search books by title
4. Filter books by rating
5. Export data to CSV
6. View scraping statistics
7. Exit
Enter your choice (1-7): 1
Enter number of pages to scrape (1-50): 2
Scraping up to 2 page(s) from books.toscrape.com...
Scraped 40 book(s) across 2 page(s). Added 40 new unique record(s). Total in memory: 40.

--- Menu ---
1. Scrape books
2. View scraped books
3. Search books by title
4. Filter books by rating
5. Export data to CSV
6. View scraping statistics
7. Exit
Enter your choice (1-7): 3
Enter book title keyword to search: light

=== Search Results for 'light' (1 records) ===
 No.                Title  Price Availability Rating                                                               Product URL
   1 A Light in the Attic £51.77     In stock    3/5 https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html

--- Menu ---
1. Scrape books
2. View scraped books
3. Search books by title
4. Filter books by rating
5. Export data to CSV
6. View scraping statistics
7. Exit
Enter your choice (1-7): 6

=== Scraping Statistics ===
Total books in memory : 40
Average price         : £34.96
Lowest price          : £12.84
Highest price          : £57.25
Average star rating   : 3.05 / 5

Rating Distribution:
  1 Star(s): 9 book(s)
  2 Star(s): 6 book(s)
  3 Star(s): 9 book(s)
  4 Star(s): 6 book(s)
  5 Star(s): 10 book(s)

Availability Summary:
  In stock: 40 book(s)

--- Menu ---
1. Scrape books
2. View scraped books
3. Search books by title
4. Filter books by rating
5. Export data to CSV
6. View scraping statistics
7. Exit
Enter your choice (1-7): 5
Successfully exported 40 unique book(s) to 'data\books.csv'.

--- Menu ---
1. Scrape books
2. View scraped books
3. Search books by title
4. Filter books by rating
5. Export data to CSV
6. View scraping statistics
7. Exit
Enter your choice (1-7): 7
Exiting Interactive Book Scraper. Goodbye!
```

---

## 🔍 Data Extraction Explanation

Each book entry on `books.toscrape.com` resides inside an `<article class="product_pod">` element. `scraper.py` extracts fields cleanly via `parse_book_card()`:

| Field | HTML Source | Processing Applied |
|---|---|---|
| `title` | `<h3><a title="...">` | Uses full `title` attribute (falling back to anchor text), normalizes whitespace |
| `price` | `<p class="price_color">` | Ensures UTF-8 decoding so currency symbol `£` is preserved cleanly |
| `availability` | `<p class="instock availability">` | Strips HTML tags and collapses extra whitespace (e.g., `In stock`) |
| `rating` | `<p class="star-rating ...">` | Maps CSS class word (`One`–`Five`) to integer `1`–`5` (`0` if missing) |
| `product_url` | `<h3><a href="...">` | Resolves relative links against current page URL using `urljoin()` |

---

## 🛡️ Error Handling

- **HTTP & Network Failures (`fetch_page`):** Catches `Timeout`, `HTTPError`, `ConnectionError`, and `RequestException`, returning clear error descriptions without crashing.
- **Missing or Empty HTML (`parse_book_card`, `parse_books_from_html`):** Returns empty lists for blank HTML and supplies safe fallbacks (`Untitled Book`, `N/A`, `Unknown`, `0`, `""`) when sub-elements are missing.
- **Data Preservation:** If a subsequent scrape fails, existing books in memory remain untouched, and `export_books_to_csv()` rejects empty exports while merging new records cleanly with any readable existing `data/books.csv`.

---

## 🧪 Testing Instructions

Run the offline mocked test suite from the repository root:

```bash
python -m unittest discover -s Level-3-Advanced/Task-6-Interactive-Web-Scraping/tests -v
```

### Verified Unit Test Coverage (`tests/test_scraper.py`)
- HTML parsing and field extraction (`title`, `price`, `availability`, `rating`, `product_url`)
- Pagination link traversal and inter-page delay calls
- Empty HTML handling and missing HTML element safety
- HTTP `404` errors and `ConnectionError` handling
- Duplicate book prevention across pages and CSV merges
- UTF-8 CSV export, existing-data preservation, and empty-export guard
- Preservation of in-memory books after a failed scrape

---

## 📷 Screenshot Evidence

![Task 6 Interactive Web Scraping Output](screenshots/task-6-interactive-web-scraping.png)
