# Cognifyz Software Development Internship
# Level 3 - Task 6: Interactive Web Scraping
# Web scraper and CSV export module for https://books.toscrape.com/

import csv
import os
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/"
DEFAULT_TIMEOUT = 10
DEFAULT_DELAY = 0.5
CSV_COLUMNS = ["title", "price", "availability", "rating", "product_url"]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV_PATH = os.path.join(BASE_DIR, "data", "books.csv")

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def decode_response_html(response):
    """
    Extracts HTML text from a Requests response while ensuring UTF-8 decoding
    so currency symbols like '£' are preserved cleanly.
    """
    encoding = getattr(response, "encoding", None)
    apparent = getattr(response, "apparent_encoding", None)

    if isinstance(encoding, str) and encoding.lower() == "iso-8859-1" and isinstance(apparent, str):
        response.encoding = "utf-8"

    return response.text


def fetch_page(url, timeout=DEFAULT_TIMEOUT):
    """
    Fetches a single web page using Requests with timeout and HTTP error handling.
    Returns a tuple: (html_text, error_message).
    """
    headers = {
        "User-Agent": "Cognifyz-Internship-BookScraper/1.0 (+educational)"
    }

    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        return decode_response_html(response), None
    except requests.exceptions.Timeout:
        return None, f"Request timed out after {timeout} seconds while fetching '{url}'."
    except requests.exceptions.HTTPError as error:
        status = error.response.status_code if error.response is not None else "Unknown"
        return None, f"HTTP error {status} while fetching '{url}': {error}"
    except requests.exceptions.ConnectionError:
        return None, f"Connection error: Could not reach '{url}'. Check your internet connection."
    except requests.exceptions.RequestException as error:
        return None, f"Network request failed for '{url}': {error}"


def extract_rating(book_card):
    """
    Extracts the numeric star rating (1 to 5) from a book card element.
    Returns 0 if the rating element or class is missing.
    """
    rating_tag = book_card.find("p", class_="star-rating")
    if not rating_tag:
        return 0

    classes = rating_tag.get("class", [])
    for cls_name in classes:
        if cls_name in RATING_MAP:
            return RATING_MAP[cls_name]
    return 0


def parse_book_card(book_card, page_url):
    """
    Extracts title, price, availability, rating, and product URL from a single
    <article class="product_pod"> element safely, handling missing tags.
    """
    # Title and URL
    title = "Untitled Book"
    product_url = ""
    heading = book_card.find("h3")
    link = heading.find("a") if heading else None

    if link:
        raw_title = link.get("title") or link.get_text(strip=True)
        if raw_title:
            title = " ".join(raw_title.split())

        href = link.get("href", "").strip()
        if href:
            product_url = urljoin(page_url, href)

    # Price
    price_tag = book_card.find("p", class_="price_color")
    price = " ".join(price_tag.get_text(strip=True).split()) if price_tag else "N/A"

    # Availability
    avail_tag = book_card.find("p", class_="instock availability")
    if avail_tag:
        availability = " ".join(avail_tag.get_text().split()) or "Unknown"
    else:
        availability = "Unknown"

    # Star rating
    rating = extract_rating(book_card)

    return {
        "title": title,
        "price": price,
        "availability": availability,
        "rating": rating,
        "product_url": product_url,
    }


def parse_books_from_html(html, page_url=BASE_URL):
    """
    Parses all book cards and the next pagination URL from page HTML.
    Returns a tuple: (books_list, next_page_url, parse_error).
    """
    if not html or not html.strip():
        return [], None, None

    try:
        soup = BeautifulSoup(html, "html.parser")
    except Exception as error:
        return [], None, f"HTML parsing failed: {error}"

    books = []
    cards = soup.find_all("article", class_="product_pod")
    for card in cards:
        book_data = parse_book_card(card, page_url)
        books.append(book_data)

    # Check for pagination link: <li class="next"><a href="...">next</a></li>
    next_page_url = None
    next_item = soup.find("li", class_="next")
    next_link = next_item.find("a") if next_item else None
    if next_link and next_link.get("href"):
        next_page_url = urljoin(page_url, next_link.get("href").strip())

    return books, next_page_url, None


def get_book_key(book):
    """
    Returns a unique identifier for deduplicating books.
    Prefers product_url; falls back to (title, price) if product_url is empty.
    """
    url = str(book.get("product_url", "")).strip()
    if url:
        return ("url", url)
    return ("meta", str(book.get("title", "")).strip().lower(), str(book.get("price", "")).strip())


def merge_unique_books(existing_books, new_books):
    """
    Combines existing and newly scraped books while preserving order and
    preventing duplicate records.
    """
    merged = []
    seen = set()

    for book in list(existing_books) + list(new_books):
        key = get_book_key(book)
        if key not in seen:
            seen.add(key)
            merged.append(book)

    return merged


def scrape_books(max_pages=1, start_url=BASE_URL, delay=DEFAULT_DELAY, timeout=DEFAULT_TIMEOUT):
    """
    Scrapes up to `max_pages` pages starting from `start_url`.
    Supports pagination, deduplication, request delays, and safe error handling.

    Returns a dictionary:
    {
        "success": bool,
        "books": list[dict],
        "pages_scraped": int,
        "error": str | None,
    }
    """
    if max_pages < 1:
        return {
            "success": False,
            "books": [],
            "pages_scraped": 0,
            "error": "Number of pages must be at least 1.",
        }

    all_books = []
    seen_keys = set()
    current_url = start_url
    pages_scraped = 0

    while current_url and pages_scraped < max_pages:
        if pages_scraped > 0 and delay > 0:
            time.sleep(delay)

        html, fetch_error = fetch_page(current_url, timeout=timeout)
        if fetch_error:
            return {
                "success": pages_scraped > 0,
                "books": all_books,
                "pages_scraped": pages_scraped,
                "error": fetch_error,
            }

        page_books, next_url, parse_error = parse_books_from_html(html, current_url)
        if parse_error:
            return {
                "success": pages_scraped > 0,
                "books": all_books,
                "pages_scraped": pages_scraped,
                "error": parse_error,
            }

        for book in page_books:
            key = get_book_key(book)
            if key not in seen_keys:
                seen_keys.add(key)
                all_books.append(book)

        pages_scraped += 1
        current_url = next_url

    return {
        "success": True,
        "books": all_books,
        "pages_scraped": pages_scraped,
        "error": None,
    }


def read_existing_csv(file_path):
    """
    Safely reads previously exported books from an existing CSV file.
    Returns (books_list, error_message).
    """
    if not os.path.exists(file_path):
        return [], None

    existing = []
    try:
        with open(file_path, "r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                if not row:
                    continue
                raw_rating = str(row.get("rating", "0")).strip()
                try:
                    rating_val = int(raw_rating)
                except ValueError:
                    rating_val = 0

                existing.append({
                    "title": str(row.get("title", "")).strip(),
                    "price": str(row.get("price", "")).strip(),
                    "availability": str(row.get("availability", "")).strip(),
                    "rating": rating_val,
                    "product_url": str(row.get("product_url", "")).strip(),
                })
        return existing, None
    except (PermissionError, UnicodeDecodeError, OSError, csv.Error) as error:
        return None, f"Could not read existing CSV '{file_path}': {error}"


def export_books_to_csv(books, file_path=DEFAULT_CSV_PATH, preserve_existing=True):
    """
    Exports scraped books to a UTF-8 CSV file with exact column headers.
    Preserves existing CSV records (if requested and readable) while preventing duplicates.
    Never overwrites existing data when `books` is empty or unreadable.

    Returns a tuple: (exported_count, error_message).
    """
    if not books:
        return 0, "No scraped books available to export."

    records_to_write = list(books)
    if preserve_existing and os.path.exists(file_path):
        existing_books, read_error = read_existing_csv(file_path)
        if read_error:
            return 0, f"Export aborted to protect existing file: {read_error}"
        records_to_write = merge_unique_books(existing_books, books)
    else:
        records_to_write = merge_unique_books([], books)

    try:
        os.makedirs(os.path.dirname(os.path.abspath(file_path)), exist_ok=True)
        with open(file_path, "w", encoding="utf-8", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=CSV_COLUMNS)
            writer.writeheader()
            for book in records_to_write:
                writer.writerow({col: book.get(col, "") for col in CSV_COLUMNS})
        return len(records_to_write), None
    except (PermissionError, OSError) as error:
        return 0, f"Could not write CSV file '{file_path}': {error}"
