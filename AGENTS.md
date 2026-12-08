# Project: Simple Web Scraper

## What this project is
A Python web scraper that downloads a web page, extracts specific data
(for example titles, prices, or links), and saves it to a CSV file.
This is a learning project, so keep the code simple and beginner-friendly.

## Tech
- Python 3.12
- `requests` to download pages
- `beautifulsoup4` to read the HTML
- Standard library `csv` to save results
- Ask me before adding any other library

## Project structure
- `scraper.py`: main script (fetch, parse, save)
- `output/`: saved CSV files go here
- `requirements.txt`: list of libraries
- `tests/`: tests, if we add them

## How to run
- Install libraries: `pip install -r requirements.txt`
- Run the scraper: `python scraper.py`

## Code style
- Add short comments explaining what each function does
- Keep functions small: one for fetching, one for parsing, one for saving
- Use clear variable names
- Handle errors (bad URL, no internet, page not found) with friendly messages

## Scraping rules
- Check the site's `robots.txt` and terms of use before scraping
- Wait at least 1 second between requests
- Set a clear User-Agent header
- Never scrape login-protected or private pages
- Never scrape personal data

## Working rules
- Ask before installing packages or deleting files
- Never overwrite existing files in `output/` without asking
- After changing code, run it and show me the result
- Explain what you changed in simple language
- Explain what you changed in simple language