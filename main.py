import json

import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
def fetch_page(url):
    data = requests.get(url , timeout=10)
    data.raise_for_status()
    data.encoding="UTF-8"
    return data.text
def parse_books(data):
    soup = BeautifulSoup(data , "html.parser")
    books = []
    for book in soup.find_all("article"):
        title_row = book.find("h3")
        title = title_row.find("a")["title"]
        price_row = book.find("div" , class_="product_price")
        price_text = price_row.find("p" , class_="price_color").text
        price = float(price_text.replace("£",""))
        current_book = {"name":title , "price":price}
        books.append(current_book)
    return books
def save_json(book):
    with open("books.json" , "w", encoding="UTF-8") as f:
        json.dump(book , f , ensure_ascii=False , indent=2)
if __name__ == "__main__":
    save_json(parse_books(fetch_page(url)))
