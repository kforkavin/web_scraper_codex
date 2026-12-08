import csv
import time
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

START_URL = "https://quotes.toscrape.com/"
USER_AGENT = "SimpleQuotesLearningScraper/1.0"
OUTPUT_PATH = Path("output/quotes.csv")


def check_scraping_allowed():
    """Check robots.txt before requesting quote pages."""
    robots = RobotFileParser()
    robots.set_url(urljoin(START_URL, "/robots.txt"))
    try:
        robots.read()
    except (OSError, URLError) as error:
        raise RuntimeError(f"Could not check the site's robots.txt: {error}") from error
    if not robots.can_fetch(USER_AGENT, START_URL):
        raise RuntimeError("The site's robots.txt does not allow this scraper to fetch the page.")


def fetch_page(session, url):
    """Download one page and report common connection and HTTP errors clearly."""
    try:
        response = session.get(url, timeout=30)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Could not download {url}: {error}") from error


def parse_quotes(page_html):
    """Extract quote text, author names, and the next page link."""
    soup = BeautifulSoup(page_html, "html.parser")
    quotes = []
    for quote_card in soup.select(".quote"):
        quote = quote_card.select_one(".text")
        author = quote_card.select_one(".author")
        if quote and author:
            quotes.append({"quote": quote.get_text(strip=True), "author": author.get_text(strip=True)})

    next_link = soup.select_one("li.next a")
    return quotes, next_link.get("href") if next_link else None


def scrape_quotes():
    """Follow each Next link and collect quotes from all pages."""
    check_scraping_allowed()
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})
    url = START_URL
    all_quotes = []
    while url:
        page_html = fetch_page(session, url)
        page_quotes, next_path = parse_quotes(page_html)
        all_quotes.extend(page_quotes)
        url = urljoin(url, next_path) if next_path else None
        if url:
            time.sleep(1)
    return all_quotes


def save_quotes(quotes):
    """Create the output folder and write quotes to a new CSV file."""
    if OUTPUT_PATH.exists():
        raise RuntimeError(f"{OUTPUT_PATH} already exists; refusing to overwrite it.")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["quote", "author"])
        writer.writeheader()
        writer.writerows(quotes)


def main():
    try:
        quotes = scrape_quotes()
        save_quotes(quotes)
        print(f"Saved {len(quotes)} quotes to {OUTPUT_PATH}.")
    except RuntimeError as error:
        print(f"Scraper error: {error}")


if __name__ == "__main__":
    main()
