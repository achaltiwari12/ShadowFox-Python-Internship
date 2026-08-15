import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

print("=" * 90)
print(f"{'Book Name':45} {'Price':15} {'Availability'}")
print("=" * 90)

for book in books:
    name = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    availability = book.find("p", class_="instock availability").text.strip()

    print(f"{name[:50]:50} {price:10} {availability}")