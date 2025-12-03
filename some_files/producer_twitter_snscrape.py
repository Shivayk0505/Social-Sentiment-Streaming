import snscrape.modules.twitter as sntwitter
import json
import time

OUTPUT_FILE = "./data/social_raw.jsonl"

def write(record):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

def scrape(query="tesla"):
    print(f"Scraping tweets for query: {query}")
    for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
        rec = {
            "source": "twitter_snscrape",
            "id": str(tweet.id),
            "text": tweet.content,
            "created_at": str(tweet.date)
        }
        write(rec)
        print("Wrote:", rec["id"])
        time.sleep(1)

        if i >= 20:
            break

if __name__ == "__main__":
    scrape("tesla")
