# Books to Scrape scraper

A small Python script that collects the title and price of every book on [Books to Scrape](https://books.toscrape.com/), a practice site for web scraping, and saves them to a JSON file and a CSV file.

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

The script goes through the catalogue one page at a time (1,000 books on 50 pages) and prints how many books it saved:

```
Saved 1000 books
```

It creates `books.json` and `books.csv` in the folder you run it from, and replaces them if they already exist. If `books.csv` is open in Excel, close it before you run the script.

## Output

Both files hold the same books.

`books.json`:

```json
[
  {
    "name": "A Light in the Attic",
    "price": 51.77
  },
  {
    "name": "Tipping the Velvet",
    "price": 53.74
  }
]
```

`books.csv`:

```csv
name,price
A Light in the Attic,51.77
Tipping the Velvet,53.74
```

| Field | Type | Description |
|---|---|---|
| `name` | string | Full book title |
| `price` | number | Price in pounds sterling (GBP), without the `£` sign |

## How it works

| Function | What it does |
|---|---|
| `fetch_page(url)` | Downloads a page and returns its HTML |
| `parse_books(data)` | Reads the title and price of each book in the HTML and returns a list |
| `next_page(data, url)` | Returns the address of the next page, or `None` on the last page |
| `save_json(books)` | Writes the list to `books.json` |
| `save_csv(books)` | Writes the list to `books.csv`, in a format Excel reads correctly |

The script repeats the first three steps until `next_page` returns `None`, then saves all the books to both files.

You can also use the functions from another script. Importing the file does not start a scrape. This example finds the cheapest book on the first page:

```python
from scraper import fetch_page, parse_books

books = parse_books(fetch_page("https://books.toscrape.com/"))
cheapest = min(books, key=lambda book: book["price"])
print(cheapest["name"], cheapest["price"])
```

## Errors

The script stops with an error, and leaves any existing `books.json` and `books.csv` unchanged, if:

- a page can't be reached or doesn't respond within 10 seconds
- the site returns an error page, such as 404 or 500
- a price isn't in the expected `£51.77` format

## Limitations

- Books are saved only at the end, so if a page fails partway through, nothing from that run is saved.
- It saves only the title and price, not the rating, stock status or category.
