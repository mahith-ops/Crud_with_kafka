# producer.py
import argparse
from core.kafka_client import make_producer, send_message
from core.config import settings
from models.crud import CrudType

def publish(key: str | None, value: dict):
    p = make_producer()
    send_message(p, settings.kafka_topic, key, value)
    p.flush()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("type", choices=[t.value for t in CrudType])
    parser.add_argument("--item-id")
    parser.add_argument("--name")
    parser.add_argument("--price", type=float)
    parser.add_argument("--quantity", type=int)
    parser.add_argument("--description")
    args = parser.parse_args()

    env = {"type": args.type, "entity": "item", "key": None, "payload": None}

    if args.type == "create":
        env["payload"] = {
            "item_id": args.item_id, "name": args.name, "price": args.price,
            "quantity": args.quantity, "description": args.description,
        }
    elif args.type in ("read", "delete"):
        env["key"] = args.item_id
    elif args.type == "update":
        env["key"] = args.item_id
        patch = {}
        if args.name is not None: patch["name"] = args.name
        if args.price is not None: patch["price"] = args.price
        if args.quantity is not None: patch["quantity"] = args.quantity
        if args.description is not None: patch["description"] = args.description
        env["payload"] = patch

    publish(key=args.item_id, value=env)
    print("Sent:", env)