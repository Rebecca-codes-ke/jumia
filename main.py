import requests
from bs4 import BeautifulSoup
import csv

# Ask user for search keyword
search = input("Enter product to search on Jumia: ")

# Build URL
url = f"https://www.jumia.co.ke/catalog/?q={search.replace(' ', '+')}"

# Send request
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("article", class_="prd")

# CSV file setup
file = open("jumia_products.csv", "w", newline="", encoding="utf-8")
writer = csv.writer(file)
writer.writerow(["Product Name", "Price", "Product Link"])

print(f"\nResults for '{search}' on Jumia:\n")

for item in products:
    name_tag = item.find("h3", class_="name")
    price_tag = item.find("div", class_="prc")
    link_tag = item.find("a")

    name = name_tag.text.strip() if name_tag else "N/A"
    price = price_tag.text.strip() if price_tag else "N/A"
    link = "https://www.jumia.co.ke" + link_tag["href"] if link_tag else "N/A"

    
    print(f"Name: {name}")
    print(f"Price: {price}")
    print(f"Link: {link}\n")


    writer.writerow([name, price, link])

file.close()
print()