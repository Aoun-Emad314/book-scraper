import csv
import json
from urllib.parse import urljoin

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
def get_book_links(data , url):
    soup= BeautifulSoup(data , "html.parser")
    page_links=[]
    for line in soup.find_all("h3"):
        book_page=line.find("a")["href"]
        page_links.append(urljoin(url,book_page))
    return page_links
def book_upc(page_links):
    upcs=[]
    for link in page_links:
        soup=BeautifulSoup(fetch_page(link),"html.parser")
        upc_el=soup.find("tr")
        upc=upc_el.find("td").text
        upcs.append(upc)
    return upcs
def upc_binder(all_books , upcs):
    for book,upc in zip(all_books,upcs):
            book["UPC"]=upc
    return all_books
def next_page(data, url):
    soup = BeautifulSoup(data , "html.parser")
    next_page =soup.find("li" , class_="next")
    if next_page is None:
        return None
    else:
        new_url_c = next_page.find("a")["href"]
        new_url =urljoin(url,new_url_c)
        return new_url

def save_json(books):
    with open("books.json" , "w", encoding="UTF-8") as f:
        json.dump( books, f , ensure_ascii=False , indent=2)
def save_csv(books):
    headers = ["name" , "price" ,"UPC"]
    with open("books.csv" , "w" ,newline="", encoding="UTF-8-sig") as f:
        writer=csv.DictWriter(f , fieldnames=headers)
        writer.writeheader()
        writer.writerows(books)

if __name__ == "__main__":
    all_books=[]
    current_url=url
    while current_url:
        print(current_url)
        html = fetch_page(current_url)

        all_books.extend(upc_binder(parse_books(html),book_upc(get_book_links(html ,current_url))))
        current_url = next_page(html , current_url)

    save_json(all_books)
    save_csv(all_books)
    print(f"Saved {len(all_books)} books")
