from confluent_kafka import Producer
import json

# Redpanda external listener (Windows access)
BOOTSTRAP = "localhost:29092"

producer = Producer({
    "bootstrap.servers": BOOTSTRAP,
    "client.id": "python-producer",
})


def delivery_report(err, msg):
    """Callback to confirm delivery"""
    if err is not None:
        print(f" Delivery failed: {err}")
    else:
        pass  # message delivered successfully (silent)


def send_to_kafka(record: dict):
    try:
        producer.produce(
            topic="raw_social",
            value=json.dumps(record).encode("utf-8"),
            callback=delivery_report
        )
        producer.poll(0)
    except Exception as e:
        print("Kafka Produce Error:", e)

    # optional flush for safety
    producer.flush(0.05)
