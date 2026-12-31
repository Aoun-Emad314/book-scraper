# Books to Scrape scraper

A small Python script that collects book titles and prices from [Books to Scrape](https://books.toscrape.com/), a practice site for web scraping, and saves them to a JSON file.

## Requirements

- Python 3
- [requests](https://pypi.org/project/requests/)
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)

## Installation

```bash
pip install requests beautifulsoup4
```

## Usage

```bash
python scraper.py
```

The script prints nothing when it succeeds. It creates `books.json` in the folder you run it from, and replaces the file if it already exists.

## Output

`books.json` holds a list of books:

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

| Field | Type | Description |
|---|---|---|
| `name` | string | Full book title |
| `price` | number | Price in pounds sterling (GBP), without the `£` sign |

## How it works

| Function | What it does |
|---|---|
| `fetch_page(url)` | Downloads the page and returns its HTML |
| `parse_books(data)` | Reads the title and price of each book in the HTML and returns a list |
| `save_json(book)` | Writes the list to `books.json` |

You can also use the functions from another script. Importing the file does not start a scrape:

```python
from scraper import fetch_page, parse_books

books = parse_books(fetch_page("https://books.toscrape.com/"))
cheapest = min(books, key=lambda book: book["price"])
print(cheapest["name"], cheapest["price"])
```

## Errors

The script stops with an error, and leaves any existing `books.json` unchanged, if:

- the site can't be reached or doesn't respond within 10 seconds
- the site returns an error page, such as 404 or 500
- a price isn't in the expected `£51.77` format

## Limitations

- It reads only the first page of the catalogue (20 books).
- It saves only the title and price, not the rating, stock status or category.
