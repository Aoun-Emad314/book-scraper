# Books to Scrape scraper

A small Python script that collects the details of every book on [Books to Scrape](https://books.toscrape.com/), a practice site for web scraping, and saves them to a JSON file and a CSV file. For each book it saves the title, price, UPC, rating, stock, category and description.

## Requirements

- Python 3
- [requests](https://pypi.org/project/requests/)
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Usage

```bash
python scraper.py
```

The script goes through all 50 pages of the catalogue and opens each book's own page to read its details. That is about 1,050 requests, so a full run takes several minutes. It prints the address of each catalogue page as it goes, then how many books it saved:

```
Saved 1000 books
```

It creates `books.json` and `books.csv` in the folder you run it from, and replaces them if they already exist. If `books.csv` is open in Excel, close it before you run the script.

## Output

Both files hold the same books. The descriptions below are shortened.

`books.json`:

```json
[
  {
    "Name": "A Light in the Attic",
    "Price": 51.77,
    "UPC": "a897fe39b1053632",
    "Rating": 3,
    "Stock": 22,
    "Category": "Poetry",
    "Description": "It's hard to imagine a world without A Light in the Attic..."
  },
  {
    "Name": "Alice in Wonderland (Alice's Adventures in Wonderland #1)",
    "Price": 55.53,
    "UPC": "cd2a2a70dd5d176d",
    "Rating": 1,
    "Stock": 1,
    "Category": "Classics",
    "Description": "N/A"
  }
]
```

`books.csv`:

```csv
Name,Price,UPC,Rating,Stock,Category,Description
A Light in the Attic,51.77,a897fe39b1053632,3,22,Poetry,It's hard to imagine a world without A Light in the Attic...
Alice in Wonderland (Alice's Adventures in Wonderland #1),55.53,cd2a2a70dd5d176d,1,1,Classics,N/A
```

| Field | Type | Description |
|---|---|---|
| `Name` | string | Full book title |
| `Price` | number | Price in pounds sterling (GBP), without the `£` sign |
| `UPC` | string | The book's unique product code |
| `Rating` | number | Star rating, from 1 to 5 |
| `Stock` | number | Number of copies available |
| `Category` | string | Book category, such as `Poetry` |
| `Description` | string | Book description, or `N/A` if the book has none |

## How it works

| Function | What it does |
|---|---|
| `fetch_page(url)` | Downloads a page and returns its HTML |
| `get_book_links(data, url)` | Finds the address of every book on a catalogue page and returns a list |
| `parse_books(page_links)` | Opens each book's page, reads its details and returns a list of books |
| `next_page(data, url)` | Returns the address of the next page, or `None` on the last page |
| `save_json(books)` | Writes the list to `books.json` |
| `save_csv(books)` | Writes the list to `books.csv`, in a format Excel reads correctly |

The script repeats the first four steps until `next_page` returns `None`, then saves all the books to both files.

You can also use the functions from another script. Importing the file does not start a scrape. This example finds the cheapest book on the first page:

```python
from scraper import fetch_page, get_book_links, parse_books

url = "https://books.toscrape.com/"
links = get_book_links(fetch_page(url), url)
books = parse_books(links)
cheapest = min(books, key=lambda book: book["Price"])
print(cheapest["Name"], cheapest["Price"])
```

## Errors

The script stops with an error, and leaves any existing `books.json` and `books.csv` unchanged, if:

- a page can't be reached or doesn't respond within 10 seconds
- the site returns an error page, such as 404 or 500
- a price isn't in the expected `£51.77` format

## Limitations

- Books are saved only at the end, so if a page fails partway through, nothing from that run is saved.
- Text is saved as the site shows it, so most descriptions end with `...more`, and some books are in categories named `Default` or `Add a comment`.
