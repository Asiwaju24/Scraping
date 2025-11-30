import requests
from bs4 import BeautifulSoup
import csv
import os
import time

BASE_URL = "https://books.toscrape.com/"


def get_soup(url):
    """Return BeautifulSoup object for the given URL."""
    response = requests.get(url)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def get_categories():
    """Scrape all category links."""
    soup = get_soup(BASE_URL)
    categories = []

    category_section = soup.find("ul", class_="nav nav-list").find("ul")
    links = category_section.find_all("a")

    for link in links:
        category_name = link.text.strip()
        category_url = BASE_URL + link["href"]
        categories.append((category_name, category_url))

    return categories


def parse_book_details(url):
    """Scrape details from a single book page."""
    soup = get_soup(url)

    title = soup.find("h1").text.strip()

    price = soup.find("p", class_="price_color").text.strip()
    availability = soup.find("p", class_="instock availability").text.strip()

    try:
        description = soup.find("div", id="product_description").find_next("p").text.strip()
    except AttributeError:
        description = "No description available"

    # Rating is in class (e.g., <p class="star-rating Three">)
    rating_tag = soup.find("p", class_="star-rating")
    rating = rating_tag["class"][-1] if rating_tag else "Unknown"

    # Image URL
    img_url = soup.find("img")["src"].replace("../../", BASE_URL)

    return {
        "title": title,
        "price": price,
        "availability": availability,
        "description": description,
        "rating": rating,
        "img_url": img_url
    }


def scrape_category(category_name, category_url, writer):
    """Scrape all books in a single category, including pagination."""
    page_url = category_url

    while True:
        soup = get_soup(page_url)
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            book_relative_url = book.find("h3").find("a")["href"].replace("../../../", "")
            book_url = BASE_URL + "catalogue/" + book_relative_url

            print(f"Scraping book: {book_url}")
            details = parse_book_details(book_url)

            # Save image
            download_image(details["img_url"], details["title"], category_name)

            # Write CSV row
            writer.writerow([category_name] + list(details.values()))

            time.sleep(0.5)  # be gentle with the server

        # Pagination check
        next_btn = soup.find("li", class_="next")
        if not next_btn:
            break
        next_page = next_btn.find("a")["href"]
        page_url = category_url.replace("index.html", "") + next_page


def download_image(img_url, title, category):
    """Download book cover image."""
    safe_title = "".join(c for c in title if c.isalnum() or c in (' ', '_')).rstrip()
    folder = f"images/{category}"
    os.makedirs(folder, exist_ok=True)

    img_path = f"{folder}/{safe_title}.jpg"

    if not os.path.exists(img_path):
        img_data = requests.get(img_url).content
        with open(img_path, "wb") as img_file:
            img_file.write(img_data)
    else:
        pass  # skip if already downloaded


def main():
    # Create CSV file
    with open("books_full_scrape.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Title", "Price", "Availability", "Description", "Rating", "Image URL"])

        categories = get_categories()

        for category_name, category_url in categories:
            print(f"\n===== Scraping category: {category_name} =====")
            scrape_category(category_name, category_url, writer)

    print("\nSCRAPING COMPLETE! Data saved to books_full_scrape.csv")


if __name__ == "__main__":
    main()
