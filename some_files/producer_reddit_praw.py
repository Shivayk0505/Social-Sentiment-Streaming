import praw
import json
import time

OUTPUT_FILE = "./data/social_raw.jsonl"

reddit = praw.Reddit(
    client_id="YOUR_REDDIT_CLIENT_ID",
    client_secret="YOUR_REDDIT_SECRET",
    user_agent="interiit-social-stream"
)

def write(r):
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(r) + "\n")

def scrape(sub="tesla"):
    for post in reddit.subreddit(sub).new(limit=20):
        rec = {
            "source": "reddit_praw",
            "id": post.id,
            "text": post.title,
            "created_at": str(post.created_utc)
        }
        write(rec)
        print("Wrote:", rec["id"])
        time.sleep(1)

if __name__ == "__main__":
    scrape("tesla")
