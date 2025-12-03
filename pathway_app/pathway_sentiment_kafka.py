import json
from confluent_kafka import Consumer
from transformers import pipeline
import os

# ----------------------------------------------
# Load HuggingFace Sentiment Model ONCE
# ----------------------------------------------
sentiment = pipeline(
    "sentiment-analysis",
    model="ProsusAI/finbert",
    tokenizer="ProsusAI/finbert"
)

print("Loaded model:", sentiment.model.name_or_path)


# ----------------------------------------------
# Kafka settings
# ----------------------------------------------
BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "redpanda:9092")
TOPIC = "raw_social"
OUT_FILE = "/app/data/pathway_output.jsonl"

conf = {
    "bootstrap.servers": BOOTSTRAP,
    "group.id": "pathway-group",
    "auto.offset.reset": "earliest",
}

consumer = Consumer(conf)
consumer.subscribe([TOPIC])

print(" Pathway Kafka Sentiment Engine Started")
print(" Listening on Kafka topic:", TOPIC)
print(" Writing results to:", OUT_FILE)

# ----------------------------------------------
# Main loop
# ----------------------------------------------
with open(OUT_FILE, "a", encoding="utf-8") as fout:
    while True:
        msg = consumer.poll(timeout=1.0)

        if msg is None:
            continue

        if msg.error():
            print(" Kafka error:", msg.error())
            continue

        try:
            data = json.loads(msg.value().decode("utf-8"))
        except Exception as e:
            print(" JSON Decode Error:", e)
            continue

        text = data.get("text", "")
        if not text:
            continue

        # Limit text for faster inference
        output = sentiment(text[:512])[0]

        result = {
            "id": data.get("id"),
            "source": data.get("source"),
            "text": text,
            "label": output["label"],
            "score": float(output["score"]),
            "created_at": data.get("created_at"),
        }

        fout.write(json.dumps(result) + "\n")
        fout.flush()

        print("✔ Processed:", result["id"], result["label"], result["score"])
