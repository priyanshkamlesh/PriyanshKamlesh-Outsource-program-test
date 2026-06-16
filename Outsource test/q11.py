"""Web Scraping Task: (5 Marks)
• Scrape this website: http://quotes.toscrape.com
• Get all quotes and authors
• Print only quotes by 'Albert Einstein'
• Save ALL quotes to 'quotes.json'
• Print total number of quotes scraped"""

import json
import requests
from bs4 import BeautifulSoup

url = "http://quotes.toscrape.com"

res = requests.get(url)

if res.status_code == 200 :
    soup = BeautifulSoup(res.text, "html.parser")
    qb = soup.find("span", class_="text").get_text()
    aut = soup.find_all("div", class_ = "quote")

    all_quotes = []

    for q in qb:
        