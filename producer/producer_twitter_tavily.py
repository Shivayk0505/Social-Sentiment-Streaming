from tavily import TavilyClient
import json
import time
import sys
import os

# Import Kafka producer helper
from kafka_producer import send_to_kafka

TAVILY_KEY = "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"
client = TavilyClient(api_key=TAVILY_KEY)


def build_queries(company):
    """More Twitter-related queries for higher coverage."""
    return [
        f"{company} twitter discussions",
        f"{company} tweets reactions",
        f"{company} tweet sentiment",
        f"{company} social media buzz",
        f"{company} viral posts twitter",
    ]


def scrape(company="tesla"):
    queries = build_queries(company)

    print(f"\n[twitter_tavily_boosted] Boosted scraping for: '{company}'")
    print(f"[twitter_tavily_boosted] Using {len(queries)} enhanced queries...\n")

    total_written = 0

    for q in queries:
        print(f"[twitter_tavily_boosted] Searching: '{q}'")

        try:
            response = client.search(
                q,
                search_depth="advanced",
                max_results=50,
            )
        except Exception as e:
            print("[ERROR calling Tavily]:", e)
            continue

        results = response.get("results", [])
        if not results:
            print(f"[NO RESULTS] for '{q}'")
            continue

        print(f"[+] Received {len(results)} results. Sending to Kafka...")

        for item in results:
            rec = {
                "source": "twitter_tavily_boosted",
                "company": company,
                "query": q,
                "id": item.get("url", ""),
                "title": item.get("title", ""),
                "text": item.get("content") or item.get("raw_content") or "",
                "meta_score": item.get("score", None),
                "created_at": item.get("published_date", ""),
            }

            send_to_kafka(rec)
            total_written += 1
            print("  -> sent:", rec["id"])
            time.sleep(0.15)

    print("-------------------------------------------------------------\n")


if __name__ == "__main__":
    company = sys.argv[1] if len(sys.argv) > 1 else "tesla"
    scrape(company.lower())
