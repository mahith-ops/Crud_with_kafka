# consumer.py
import json
import logging
from core.kafka_client import make_consumer
from models.crud import Envelope
from handler import handle

logger = logging.getLogger(__name__)

def run_consumer():
    c = make_consumer()
    logger.info("🎧 Consumer listening for messages...")
    try:
        while True:
            msg = c.poll(1.0)  # seconds
            if msg is None:
                continue
            if msg.error():
                logger.error(f"Kafka error: {msg.error()}")
                continue

            try:
                value = json.loads(msg.value().decode("utf-8"))
                env = Envelope.model_validate(value)
                res = handle(env)
                logger.info(f"✅ Processed message: {res}")
            except Exception as ex:
                logger.error(f"❌ Failed to process message: {msg.value()} -> {ex}")
    except KeyboardInterrupt:
        logger.info("🛑 Consumer interrupted by user")
    finally:
        c.close()
        logger.info("🔌 Consumer connection closed")

def run():
    run_consumer()

if __name__ == "__main__":
    run()