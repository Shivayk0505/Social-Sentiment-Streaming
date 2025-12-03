import snscrape.modules.reddit as snreddit
import json
import time

OUTPUT_FILE = "./data/social_raw.jsonl"

# Prevent duplicates
seen_ids = set()

def write(record):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

def scrape_reddit(
    query="tesla",
    subreddits=["wallstreetbets", "stocks", "technology"],
    max_items=50
):
    print(f"\n[reddit_snscrape] Searching for: {query}")
    print(f"Using subreddits: {', '.join(subreddits)}")
    count = 0

    for sub in subreddits:
        search = f"subreddit:{sub} {query}"
        print(f"\n[reddit_snscrape] → Searching: {search}")

        for post in snreddit.RedditSearchScraper(search).get_items():
            # Stop after max items
            if count >= max_items:
                print("\n[reddit_snscrape] Completed scraping.")
                return

            # Avoid duplicates
            if post.id in seen_ids:
                continue

            seen_ids.add(post.id)

            # Extract text safely
            body = ""
            try:
                body = post.selftext
            except:
                body = ""

            full_text = f"{post.title}\n{body}".strip()

            record = {
                "source": "reddit_snscrape",
                "id": str(post.id),
                "title": post.title,
                "text": full_text,
                "subreddit": sub,
                "created_at": str(post.date)
            }

            write(record)
            print("Wrote:", record["id"], "| Subreddit:", sub)
            count += 1

            time.sleep(0.5)  # Prevent rate limiting

    print("\n[reddit_snscrape] Finished all subreddits.")

if __name__ == "__main__":
    scrape_reddit(
        query="tesla",
        subreddits=["stocks", "technology", "wallstreetbets"],
        max_items=40
    )
