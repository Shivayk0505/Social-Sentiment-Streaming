import asyncio
from twscrape import API
import json
import time

OUTPUT_FILE = "./data/social_raw.jsonl"
DB_PATH = "twscrape.db"

def write(record):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

async def scrape(query="tesla", limit=20):
    print(f"[twitter_twscrape] Searching tweets for '{query}'")

    api = API(DB_PATH)

    # Load internal twscrape tokens
    accounts = await api.pool.get_all()
    if not accounts:
        print("[twitter_twscrape] Using built-in guest access (twscrape >= 0.17)")

    count = 0

    async for tweet in api.search(query):
        rec = {
            "source": "twitter_twscrape",
            "id": tweet.id,
            "text": tweet.rawContent,
            "created_at": str(tweet.date)
        }

        write(rec)
        print("Wrote:", rec["id"], "|", rec["text"][:60], "...")
        time.sleep(0.3)

        count += 1
        if count >= limit:
            break

if __name__ == "__main__":
    asyncio.run(scrape("tesla"))
