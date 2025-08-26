import requests
from bs4 import BeautifulSoup
import csv

# URL for car cover search results on OLX
url = "https://www.olx.in/items/q-car-cover"

# Send HTTP request
response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

# Open a CSV file to store results
with open("car_cover_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Location", "Posted On", "Link"])

    # Extract product listings
    for item in soup.find_all("li", class_="EIR5N"):  
        title_tag = item.find("span", class_="_2tW1I")
        price_tag = item.find("span", class_="_89yzn")
        location_tag = item.find("span", class_="tjgMj")
        date_tag = item.find("span", class_="zLvFQ")
        link_tag = item.find("a", href=True)

        title = title_tag.text.strip() if title_tag else "N/A"
        price = price_tag.text.strip() if price_tag else "N/A"
        location = location_tag.text.strip() if location_tag else "N/A"
        posted_on = date_tag.text.strip() if date_tag else "N/A"
        link = "https://www.olx.in" + link_tag["href"] if link_tag else "N/A"

        writer.writerow([title, price, location, posted_on, link])

print("Car cover search results saved in 'car_cover_results.csv'")
