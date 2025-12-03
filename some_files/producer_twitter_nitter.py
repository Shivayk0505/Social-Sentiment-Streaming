import requests
from bs4 import BeautifulSoup
import json
import time

OUTPUT_FILE = "./data/social_raw.jsonl"

# Working Nitter instances (updated)
NITTER_SITES = [
    "https://nitter.net",
    "https://nitter.cz",
    "https://nitter.it",
    "https://nitter.privacydev.net",
    "https://nitter.lacontrevoie.fr",
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/115.0"
}

def write(record):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

def scrape(query="tesla", limit=20):
    print(f"[twitter_nitter] Searching tweets for '{query}'")

    for base in NITTER_SITES:
        try:
            url = f"{base}/search?f=tweets&q={query}"
            print(f"[twitter_nitter] Using mirror: {base}")

            response = requests.get(url, headers=HEADERS, timeout=10)
            
            if response.status_code != 200:
                print(f"  Mirror failed with status {response.status_code}. Trying next...")
                continue

            soup = BeautifulSoup(response.text, "html.parser")

            # Find tweet content blocks
            tweets = soup.find_all("div", class_="tweet-content")

            if not tweets:
                print("  No tweets found on this mirror. Trying next...")
                continue

            print(f"  Found {len(tweets)} tweets. Writing first {limit}...")

            count = 0
            for t in tweets:
                text = t.text.strip()
                if not text:
                    continue

                tweet_link = t.parent.get("href", "")
                record = {
                    "source": "twitter_nitter",
                    "id": f"{base}{tweet_link}",
                    "text": text,
                    "created_at": ""
                }

                write(record)
                print("Wrote:", record["id"])
                count += 1
                time.sleep(0.5)

                if count >= limit:
                    return

            return

        except Exception as e:
            print(f"  Mirror {base} failed. Error:", e)
            continue

    print("[twitter_nitter] All Nitter mirrors failed.")

if __name__ == "__main__":
    scrape("tesla")
