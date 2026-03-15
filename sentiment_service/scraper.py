import requests
from bs4 import BeautifulSoup


def scrape_news(stock=None):

    if stock:
        url = f"https://finance.yahoo.com/quote/{stock}/news"
    else:
        url = "https://finance.yahoo.com/"

    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for item in soup.select("h3"):
        text = item.text.strip()

        if len(text) > 20:
            headlines.append(text)

    return headlines[:10]