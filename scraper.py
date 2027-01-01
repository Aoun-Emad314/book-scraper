import csv
import json
import re
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
def fetch_page(url):
    data = requests.get(url , timeout=10)
    data.raise_for_status()
    data.encoding="UTF-8"
    return data.text
def parse_books(page_links):
    books=[]
    for link in page_links:
        soup=BeautifulSoup(fetch_page(link),"html.parser")
        main_info= soup.find("div" , class_="col-sm-6 product_main")
        title = main_info.find("h1").text
        price_text = main_info.find("p" , class_="price_color").text
        price = float(price_text.replace("£",""))
        upc_el=soup.find("tr")
        upc=upc_el.find("td").text
        rating_row = main_info.find("p",class_="star-rating")
        rating=rating_row["class"][1]
        match rating:
            case "Zero":
                rating=0
            case "One":
                rating=1
            case "Two":
                rating=2
            case "Three":
                rating=3
            case "Four":
                rating=4
            case "Five":
                rating=5
        availablility=main_info.find("p" , class_="instock availability").text
        stock_number=int((re.findall(r"\d+", availablility))[0])
        category_row = soup.find("ul",class_="breadcrumb")
        category=((category_row.find_all("li"))[2]).find("a").text
        description_row=soup.find("article" , class_="product_page")
        description=((description_row.find_all("p" , recursive=False)))
        if description == []:
            description="N/A"
        else:
            description=(description[0]).text
        current_book={"Name":title , "Price":price , "UPC":upc , "Rating":rating ,"Stock":stock_number ,"Category":category, "Description":description}
        books.append(current_book)
    return books
def get_book_links(data , url):
    soup= BeautifulSoup(data , "html.parser")
    page_links=[]
    for line in soup.find_all("h3"):
        book_page=line.find("a")["href"]
        page_links.append(urljoin(url,book_page))
    return page_links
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
    headers = ["Name" , "Price" ,"UPC","Rating" , "Stock" , "Category" , "Description"]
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

        all_books.extend(parse_books(get_book_links(html,current_url)))
        current_url = next_page(html , current_url)

    save_json(all_books)
    save_csv(all_books)
    print(f"Saved {len(all_books)} books")
