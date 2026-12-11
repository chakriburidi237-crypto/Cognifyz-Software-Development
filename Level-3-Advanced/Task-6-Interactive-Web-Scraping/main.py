# Cognifyz Software Development Internship
# Level 3 - Task 6: Interactive Web Scraping
# Interactive menu-driven CLI application using Requests, BeautifulSoup4, and Pandas

import os
import re
import sys

import pandas as pd

from scraper import (
    DEFAULT_CSV_PATH,
    export_books_to_csv,
    merge_unique_books,
    scrape_books,
)


def configure_console_encoding():
    """
    Configures UTF-8 console output when supported so symbols like '£' print safely.
    """
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def build_books_dataframe(books):
    """
    Builds a cleanly formatted Pandas DataFrame from a list of book dictionaries.
    """
    df = pd.DataFrame(books)
    if df.empty:
        return df

    display_df = df.copy()
    display_df.insert(0, "no", range(1, len(display_df) + 1))
    display_df["title"] = display_df["title"].apply(
        lambda text: text if len(text) <= 45 else text[:42] + "..."
    )
    display_df["rating"] = display_df["rating"].apply(
        lambda val: f"{val}/5" if isinstance(val, int) and val > 0 else "N/A"
    )
    display_df = display_df.rename(
        columns={
            "no": "No.",
            "title": "Title",
            "price": "Price",
            "availability": "Availability",
            "rating": "Rating",
            "product_url": "Product URL",
        }
    )
    return display_df


def display_books_table(books, heading="Scraped Books"):
    """
    Displays a list of book dictionaries neatly in the terminal using Pandas.
    """
    df = build_books_dataframe(books)
    if df.empty:
        print("No books to display.")
        return

    print(f"\n=== {heading} ({len(df)} records) ===")
    with pd.option_context(
        "display.max_rows", None,
        "display.max_columns", None,
        "display.width", 140,
        "display.max_colwidth", 65,
    ):
        print(df.to_string(index=False))
    print()


def parse_numeric_price(price_text):
    """
    Extracts a floating-point number from a price string (e.g., '£51.77' -> 51.77).
    Returns None if no valid numeric price is present.
    """
    match = re.search(r"\d+(?:\.\d+)?", str(price_text))
    if not match:
        return None
    try:
        return float(match.group(0))
    except ValueError:
        return None


def handle_scrape_books(books):
    """
    Prompts the user for page count, runs the scraper, and safely merges new records
    into memory without discarding previously scraped books on failure.
    """
    raw_pages = input("Enter number of pages to scrape (1-50): ").strip()
    try:
        max_pages = int(raw_pages)
        if max_pages < 1 or max_pages > 50:
            print("Error: Please enter a whole number between 1 and 50.")
            return books
    except ValueError:
        print(f"Error: '{raw_pages}' is not a valid integer. Please enter a number between 1 and 50.")
        return books

    print(f"Scraping up to {max_pages} page(s) from books.toscrape.com...")
    result = scrape_books(max_pages=max_pages)

    if not result["success"]:
        print(f"Scraping failed: {result['error']}")
        if books:
            print(f"Existing {len(books)} scraped book(s) were preserved.")
        return books

    scraped = result["books"]
    if not scraped:
        print("Scraping completed, but no books were found on the page(s).")
        return books

    updated_books = merge_unique_books(books, scraped)
    newly_added = len(updated_books) - len(books)

    print(
        f"Scraped {len(scraped)} book(s) across {result['pages_scraped']} page(s). "
        f"Added {newly_added} new unique record(s). Total in memory: {len(updated_books)}."
    )
    if result["error"]:
        print(f"Warning during pagination: {result['error']}")

    return updated_books


def handle_view_books(books):
    """
    Displays all currently scraped books if data is available.
    """
    if not books:
        print("No scraped data available. Please scrape books first (Option 1).")
        return
    display_books_table(books, heading="Scraped Books")


def handle_search_books(books):
    """
    Searches scraped books by case-insensitive title substring.
    """
    if not books:
        print("No scraped data available. Please scrape books first (Option 1).")
        return

    query = input("Enter book title keyword to search: ").strip()
    if not query:
        print("Error: Search keyword cannot be empty.")
        return

    matches = [book for book in books if query.lower() in book["title"].lower()]
    if not matches:
        print(f"No books matched '{query}'.")
        return

    display_books_table(matches, heading=f"Search Results for '{query}'")


def handle_filter_by_rating(books):
    """
    Filters scraped books by exact star rating (1 to 5).
    """
    if not books:
        print("No scraped data available. Please scrape books first (Option 1).")
        return

    raw_rating = input("Enter star rating to filter by (1-5): ").strip()
    try:
        rating = int(raw_rating)
        if rating < 1 or rating > 5:
            print("Error: Rating must be between 1 and 5.")
            return
    except ValueError:
        print(f"Error: '{raw_rating}' is not a valid rating. Please enter 1 to 5.")
        return

    matches = [book for book in books if book.get("rating") == rating]
    if not matches:
        print(f"No books found with a {rating}-star rating.")
        return

    display_books_table(matches, heading=f"Books Rated {rating}/5 Stars")


def handle_export_csv(books, file_path=DEFAULT_CSV_PATH):
    """
    Exports in-memory scraped books to data/books.csv while preserving existing
    non-duplicate records safely.
    """
    if not books:
        print("No scraped data available to export. Please scrape books first (Option 1).")
        return

    total_saved, error = export_books_to_csv(books, file_path=file_path, preserve_existing=True)
    if error:
        print(f"Export failed: {error}")
        return

    relative_path = os.path.relpath(file_path, os.path.dirname(os.path.abspath(__file__)))
    print(f"Successfully exported {total_saved} unique book(s) to '{relative_path}'.")


def handle_view_statistics(books):
    """
    Computes and displays summary statistics for scraped books using Pandas.
    """
    if not books:
        print("No scraped data available. Please scrape books first (Option 1).")
        return

    df = pd.DataFrame(books)
    df["numeric_price"] = df["price"].apply(parse_numeric_price)
    valid_prices = df["numeric_price"].dropna()
    valid_ratings = df[df["rating"] > 0]["rating"]

    print("\n=== Scraping Statistics ===")
    print(f"Total books in memory : {len(df)}")

    if not valid_prices.empty:
        print(f"Average price         : £{valid_prices.mean():.2f}")
        print(f"Lowest price          : £{valid_prices.min():.2f}")
        print(f"Highest price         : £{valid_prices.max():.2f}")
    else:
        print("Price statistics      : Unavailable")

    if not valid_ratings.empty:
        print(f"Average star rating   : {valid_ratings.mean():.2f} / 5")
        print("\nRating Distribution:")
        rating_counts = valid_ratings.value_counts().sort_index()
        for stars, count in rating_counts.items():
            print(f"  {stars} Star(s): {count} book(s)")
    else:
        print("Rating statistics     : Unavailable")

    print("\nAvailability Summary:")
    avail_counts = df["availability"].value_counts()
    for status, count in avail_counts.items():
        print(f"  {status}: {count} book(s)")
    print()


def main():
    """
    Runs the interactive menu loop for the Book Scraper application.
    """
    configure_console_encoding()
    books = []

    print("=== Welcome to the Interactive Book Scraper ===")
    print("Target Website: https://books.toscrape.com/")

    while True:
        print("\n--- Menu ---")
        print("1. Scrape books")
        print("2. View scraped books")
        print("3. Search books by title")
        print("4. Filter books by rating")
        print("5. Export data to CSV")
        print("6. View scraping statistics")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            books = handle_scrape_books(books)
        elif choice == "2":
            handle_view_books(books)
        elif choice == "3":
            handle_search_books(books)
        elif choice == "4":
            handle_filter_by_rating(books)
        elif choice == "5":
            handle_export_csv(books)
        elif choice == "6":
            handle_view_statistics(books)
        elif choice == "7":
            print("Exiting Interactive Book Scraper. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
