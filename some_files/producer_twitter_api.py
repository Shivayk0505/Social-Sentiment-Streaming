import tweepy
import json
import time

OUTPUT_FILE = "./data/social_raw.jsonl"
BEARER_TOKEN = "YOUR_TWITTER_BEARER_TOKEN"

client = tweepy.Client(bearer_token=BEARER_TOKEN)

def write(record):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

def scrape(query="tesla"):
    response = client.search_recent_tweets(
        query=query,
        max_results=20,
        tweet_fields=["created_at"]
    )

    if not response.data:
        print("No tweets found.")
        return

    for t in response.data:
        rec = {
            "source": "twitter_api",
            "id": t.id,
            "text": t.text,
            "created_at": str(t.created_at)
        }
        write(rec)
        print("Wrote:", rec["id"])
        time.sleep(1)

if __name__ == "__main__":
    scrape("tesla")
