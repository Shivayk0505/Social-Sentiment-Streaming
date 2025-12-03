import requests
from bs4 import BeautifulSoup
import time
import json
import sys
import os

# Import Kafka producer helper
from kafka_producer import send_to_kafka

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/115.0"
}


def scrape(company="tesla", subreddit="stocks", limit=20):
    print(f"[reddit_html] Searching r/{subreddit} for '{company}'")

    search_query = company.replace(" ", "+")
    url = f"https://old.reddit.com/r/{subreddit}/search/?q={search_query}&restrict_sr=1&sort=new"

    try:
        response = requests.get(url, headers=HEADERS)
    except Exception as e:
        print("Request failed:", e)
        return

    if response.status_code != 200:
        print("Request blocked or failed:", response.status_code)
        return

    soup = BeautifulSoup(response.text, "html.parser")
    posts = soup.find_all("div", class_="search-result")

    if not posts:
        print("No posts found.")
        return

    count = 0
    for p in posts:
        title_tag = p.find("a", class_="search-title")
        if not title_tag:
            continue

        title = title_tag.text.strip()
        link = title_tag.get("href", "")

        record = {
            "source": "reddit_html",
            "company": company,
            "subreddit": subreddit,
            "id": link,
            "text": title,
            "created_at": ""
        }

        send_to_kafka(record)
        print("Sent to Kafka:", record["id"])
        count += 1

        time.sleep(0.5)
        if count >= limit:
            break

    if count == 0:
        print("Scraper ran but no valid posts found.")


if __name__ == "__main__":
    company = sys.argv[1] if len(sys.argv) > 1 else "tesla"
    subreddit = sys.argv[2] if len(sys.argv) > 2 else "stocks"

    scrape(company, subreddit)
