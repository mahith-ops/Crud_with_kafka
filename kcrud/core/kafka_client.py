# core/kafka_client.py
import json
from confluent_kafka import Producer, Consumer
from core.config import settings

def _delivery_report(err, msg):
    if err is not None:
        print(f"Delivery failed: {err}")
    else:
        pass  # delivered

def make_producer() -> Producer:
    return Producer({
        "bootstrap.servers": settings.kafka_bootstrap,
        "enable.idempotence": True,
        "linger.ms": 10,
        "acks": "all",
    })

def make_consumer() -> Consumer:
    c = Consumer({
    "bootstrap.servers": settings.kafka_bootstrap,
    "group.id": settings.kafka_group,
    "auto.offset.reset": "earliest",
    "enable.auto.commit": True,
    # more forgiving timings
    "session.timeout.ms": 45000,         # default ~10s; increase to 45s
    "max.poll.interval.ms": 300000,      # 5 min for slower handlers
    "heartbeat.interval.ms": 3000,       # send heartbeats every 3s
})
    c.subscribe([settings.kafka_topic])
    return c

def send_message(p: Producer, topic: str, key: str | None, value: dict):
    p.produce(
        topic=topic,
        key=key.encode("utf-8") if key else None,
        value=json.dumps(value).encode("utf-8"),
        on_delivery=_delivery_report,
    )
    p.poll(0)  # serve callbacks