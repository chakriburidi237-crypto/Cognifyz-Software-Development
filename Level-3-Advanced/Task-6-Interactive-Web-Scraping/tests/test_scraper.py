# Cognifyz Software Development Internship
# Level 3 - Task 6: Interactive Web Scraping
# Unit tests for scraper.py and main.py using mocked HTTP responses

import csv
import os
import sys
import tempfile
import unittest
from unittest.mock import MagicMock, patch

import requests

TASK6_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TASK6_DIR not in sys.path:
    sys.path.insert(0, TASK6_DIR)

import main as app_main
import scraper


SAMPLE_PAGE_1_HTML = """
<html>
  <body>
    <ol class="row">
      <li>
        <article class="product_pod">
          <p class="star-rating Three"></p>
          <h3><a href="catalogue/a-light-in-the-attic_1000/index.html" title="A Light in the Attic">A Light in the ...</a></h3>
          <p class="price_color">£51.77</p>
          <p class="instock availability"><i class="icon-ok"></i> In stock </p>
        </article>
      </li>
      <li>
        <article class="product_pod">
          <p class="star-rating Five"></p>
          <h3><a href="catalogue/tipping-the-velvet_999/index.html" title="Tipping the Velvet">Tipping the Velvet</a></h3>
          <p class="price_color">£53.74</p>
          <p class="instock availability"> In stock </p>
        </article>
      </li>
    </ol>
    <ul class="pager">
      <li class="next"><a href="catalogue/page-2.html">next</a></li>
    </ul>
  </body>
</html>
"""

SAMPLE_PAGE_2_HTML = """
<html>
  <body>
    <ol class="row">
      <li>
        <article class="product_pod">
          <p class="star-rating One"></p>
          <h3><a href="soumission_998/index.html" title="Soumission">Soumission</a></h3>
          <p class="price_color">£50.10</p>
          <p class="instock availability">In stock</p>
        </article>
      </li>
      <li>
        <article class="product_pod">
          <p class="star-rating Five"></p>
          <h3><a href="../catalogue/tipping-the-velvet_999/index.html" title="Tipping the Velvet">Tipping the Velvet</a></h3>
          <p class="price_color">£53.74</p>
          <p class="instock availability">In stock</p>
        </article>
      </li>
    </ol>
  </body>
</html>
"""

MISSING_ELEMENTS_HTML = """
<html>
  <body>
    <article class="product_pod">
      <h3><a>Incomplete Book</a></h3>
    </article>
  </body>
</html>
"""


def make_mock_response(html_text, status_code=200, encoding="utf-8"):
    response = MagicMock()
    response.text = html_text
    response.status_code = status_code
    response.encoding = encoding
    response.apparent_encoding = encoding

    if status_code >= 400:
        http_err = requests.exceptions.HTTPError(f"{status_code} Error", response=response)
        response.raise_for_status.side_effect = http_err
    else:
        response.raise_for_status.return_value = None

    return response


class TestScraper(unittest.TestCase):
    def test_parse_books_success_and_fields(self):
        books, next_url, parse_err = scraper.parse_books_from_html(
            SAMPLE_PAGE_1_HTML, "https://books.toscrape.com/"
        )
        self.assertIsNone(parse_err)
        self.assertEqual(len(books), 2)
        self.assertEqual(next_url, "https://books.toscrape.com/catalogue/page-2.html")

        self.assertEqual(books[0]["title"], "A Light in the Attic")
        self.assertEqual(books[0]["price"], "£51.77")
        self.assertEqual(books[0]["availability"], "In stock")
        self.assertEqual(books[0]["rating"], 3)
        self.assertEqual(
            books[0]["product_url"],
            "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
        )

        self.assertEqual(books[1]["title"], "Tipping the Velvet")
        self.assertEqual(books[1]["rating"], 5)

    def test_empty_html(self):
        books, next_url, parse_err = scraper.parse_books_from_html("", "https://books.toscrape.com/")
        self.assertEqual(books, [])
        self.assertIsNone(next_url)
        self.assertIsNone(parse_err)

    def test_missing_html_elements_handled_safely(self):
        books, next_url, parse_err = scraper.parse_books_from_html(
            MISSING_ELEMENTS_HTML, "https://books.toscrape.com/"
        )
        self.assertIsNone(parse_err)
        self.assertIsNone(next_url)
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0]["title"], "Incomplete Book")
        self.assertEqual(books[0]["price"], "N/A")
        self.assertEqual(books[0]["availability"], "Unknown")
        self.assertEqual(books[0]["rating"], 0)
        self.assertEqual(books[0]["product_url"], "")

    @patch("scraper.time.sleep")
    @patch("scraper.requests.get")
    def test_pagination_and_duplicate_prevention(self, mock_get, mock_sleep):
        mock_get.side_effect = [
            make_mock_response(SAMPLE_PAGE_1_HTML),
            make_mock_response(SAMPLE_PAGE_2_HTML),
        ]

        result = scraper.scrape_books(max_pages=3, delay=0.5)

        self.assertTrue(result["success"])
        self.assertIsNone(result["error"])
        self.assertEqual(result["pages_scraped"], 2)
        # Page 1 has 2 books, Page 2 has 2 books but 1 duplicates Tipping the Velvet
        self.assertEqual(len(result["books"]), 3)
        titles = [b["title"] for b in result["books"]]
        self.assertEqual(titles, ["A Light in the Attic", "Tipping the Velvet", "Soumission"])
        mock_sleep.assert_called_once_with(0.5)

    @patch("scraper.requests.get")
    def test_http_error_handled(self, mock_get):
        mock_get.return_value = make_mock_response("Not Found", status_code=404)

        result = scraper.scrape_books(max_pages=1, delay=0)

        self.assertFalse(result["success"])
        self.assertEqual(result["books"], [])
        self.assertIn("HTTP error 404", result["error"])

    @patch("scraper.requests.get")
    def test_connection_error_handled(self, mock_get):
        mock_get.side_effect = requests.exceptions.ConnectionError("Network unreachable")

        result = scraper.scrape_books(max_pages=1, delay=0)

        self.assertFalse(result["success"])
        self.assertEqual(result["books"], [])
        self.assertIn("Connection error", result["error"])

    def test_csv_export_dedup_and_preserve_existing(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            csv_path = os.path.join(tmp_dir, "books.csv")
            book_a = {
                "title": "Book A",
                "price": "£10.00",
                "availability": "In stock",
                "rating": 4,
                "product_url": "https://books.toscrape.com/a.html",
            }
            book_b = {
                "title": "Book B",
                "price": "£20.00",
                "availability": "In stock",
                "rating": 5,
                "product_url": "https://books.toscrape.com/b.html",
            }

            # First export with an internal duplicate
            count1, err1 = scraper.export_books_to_csv([book_a, book_a], file_path=csv_path)
            self.assertIsNone(err1)
            self.assertEqual(count1, 1)

            # Second export merges Book B while preserving Book A without duplicating Book A
            count2, err2 = scraper.export_books_to_csv([book_a, book_b], file_path=csv_path)
            self.assertIsNone(err2)
            self.assertEqual(count2, 2)

            # Empty export must NOT overwrite existing CSV data
            count3, err3 = scraper.export_books_to_csv([], file_path=csv_path)
            self.assertEqual(count3, 0)
            self.assertIsNotNone(err3)

            with open(csv_path, "r", encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 2)
            self.assertEqual(list(rows[0].keys()), scraper.CSV_COLUMNS)
            self.assertEqual([r["title"] for r in rows], ["Book A", "Book B"])

    @patch("main.scrape_books")
    @patch("builtins.input", return_value="1")
    def test_failed_scrape_preserves_existing_books(self, _mock_input, mock_scrape):
        existing = [
            {
                "title": "Existing Book",
                "price": "£12.00",
                "availability": "In stock",
                "rating": 4,
                "product_url": "https://books.toscrape.com/existing.html",
            }
        ]
        mock_scrape.return_value = {
            "success": False,
            "books": [],
            "pages_scraped": 0,
            "error": "Connection error",
        }

        updated = app_main.handle_scrape_books(existing)
        self.assertEqual(updated, existing)


if __name__ == "__main__":
    unittest.main(verbosity=2)
