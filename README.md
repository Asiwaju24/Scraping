BooksToScrape — Python Web Scraping Project

This project is a complete web scraper built with Python, Requests, and BeautifulSoup. It crawls the entire BooksToScrape website, which is a public site created specifically for practicing web scraping.

The script extracts book details including:

Title

Price

Availability

Product description

Star rating

Image URL

Category


It also downloads all book cover images, handles pagination, and saves the collected data into a CSV file.



Features

Scrapes all categories on the site

Follows pagination automatically

Extracts detailed information for every book

Saves data in a structured CSV file

Downloads book cover images into category-based folders

Includes simple error handling and request delays




Requirements

Python 3.x

requests

beautifulsoup4


Install dependencies:

pip install requests beautifulsoup4



How to Run

python scrape.py

After running the script:

A file named books_full_scrape.csv will be created

All book cover images will be saved inside an images/ folder, grouped by category




Project Structure

├── scrape.py
├── books_full_scrape.csv    # Generated automatically after running the script
├── images/
│   ├── Travel/
│   ├── Mystery/
│   ├── Fiction/
│   └── ...
└── README.md


Target Website

BooksToScrape: https://books.toscrape.com
This website exists for training and testing scraping skills, so it is safe and legal to scrape
