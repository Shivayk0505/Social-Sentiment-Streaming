from tavily import TavilyClient
import json
import time
import sys
import os

# Import Kafka producer helper
from kafka_producer import send_to_kafka

TAVILY_KEY = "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"   # your key here
client = TavilyClient(api_key=TAVILY_KEY)


def build_query(company):
    """Smart query builder"""
    return f"{company} stock news"


def scrape(company="tesla"):
    query = build_query(company)
    print(f"[tavily_web] Searching web for company: '{company}'")
    print(f"[tavily_web] Query used: '{query}'")

    try:
        response = client.search(
            query=query,
            search_depth="advanced",
            max_results=25,
            include_images=False,
        )
    except Exception as e:
        print("[tavily_web] ERROR calling Tavily:", e)
        return

    results = response.get("results", [])
    if not results:
        print("[tavily_web] No web results found.")
        return

    print(f"[tavily_web] Got {len(results)} results, sending to Kafka...")

    for item in results[:25]:
        rec = {
            "source": "tavily_web",
            "company": company,
            "id": item.get("url", ""),
            "title": item.get("title", ""),
            "text": item.get("content") or item.get("raw_content") or "",
            "meta_score": item.get("score", None),
            "created_at": item.get("published_date", ""),
        }

        send_to_kafka(rec)
        print("Sent to Kafka:", rec["id"])
        time.sleep(0.2)

    print("[tavily_web] Completed scraping.")


if __name__ == "__main__":
    company = sys.argv[1] if len(sys.argv) > 1 else "tesla"
    scrape(company.lower())
