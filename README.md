## Real-Time Streaming Social Sentiment Pipeline

# Docker + Redpanda + Pathway + Python Producers

This project implements a real-time social media sentiment analysis pipeline using:

Python producers (Twitter Tavily, Reddit HTML scraper, Tavily Web Search)

Redpanda (Kafka-compatible message broker)

Pathway (Real-time dataflow engine + HuggingFace sentiment model)

Docker (to run Redpanda + Pathway anywhere)

Processed sentiment outputs are written to:

data/pathway_output.jsonl

## Features

Fetches real-time social signals from multiple sources:

Twitter (via Tavily)

Reddit (HTML scraping)

Tavily Web Search

Unified producer runs all sources together

Events streamed to Redpanda via Kafka API

Pathway performs continuous sentiment analysis

Entire pipeline works on Windows / Linux / macOS using Docker

## Architecture

Unified Producer (Python)
|
v
Redpanda (Kafka Topic: raw_social)
|
v
Pathway Engine (Docker)

HuggingFace sentiment model

Writes to data/pathway_output.jsonl
|
v
Sentiment Data

## Requirements

You only need:

Docker Desktop

(Optional) Python 3.10+ for producers

No additional system packages required.

## Folder Structure

social-sentiment-streaming/
│
├── producer/
│ ├── producer_twitter_tavily.py
│ ├── producer_reddit_html.py
│ ├── producer_tavily_web.py
│ └── unified_producer.py
│
├── pathway_app/
│ ├── pathway_sentiment_kafka.py
│ ├── requirements-pathway.txt
│
├── data/
│ ├── pathway_output.jsonl
│ └── social_raw.jsonl
│
├── Dockerfile.pathway
├── docker-compose.yml
└── README.md

## Step 1 — Build Docker Images

Run inside project folder:

docker compose build --no-cache

This builds:

Redpanda container

Pathway engine container (with Transformers + Torch)

## Step 2 — Start the Streaming Pipeline

docker compose up -d

Check containers:

docker ps

You should see:

social-sentiment-streaming-redpanda-1

pathway-engine

## Step 3 — Run Unified Producer (Local Machine)

Runs all scrapers and pushes data to Redpanda topic raw_social:

python producer/unified_producer.py tesla

## Step 4 — Watch Real-Time Sentiment Output

Windows PowerShell:

Get-Content data\pathway_output.jsonl -Tail 30 -Wait

Linux/macOS:

tail -f data/pathway_output.jsonl

Example:

{"text": "Tesla rises", "label": "POSITIVE", "score": 0.98}
{"text": "Market crash incoming", "label": "NEGATIVE", "score": 0.99}

Stop the Pipeline

docker compose down

Rebuild After Code Changes

If you modified any of the following:

pathway_sentiment_kafka.py

requirements-pathway.txt

Dockerfile.pathway

Rebuild:

docker compose build --no-cache
docker compose up -d

Running on Another Machine

Copy the entire folder.

Then run:

docker compose build --no-cache
docker compose up -d
python producer/unified_producer.py tesla

Works anywhere Docker is available.