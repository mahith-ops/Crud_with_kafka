from pymongo import MongoClient, ReturnDocument
from core.config import settings

_client = MongoClient(settings.mongo_uri)
_coll = _client[settings.mongo_db][settings.mongo_coll]

def create_item(doc: dict) -> str:
    doc = {**doc, "name": doc["name"].strip()}
    _coll.update_one({"item_id": doc["item_id"]}, {"$set": doc}, upsert=True)
    return doc["item_id"]

def read_item(item_id: str) -> dict | None:
    return _coll.find_one({"item_id": item_id}, {"_id": 0})

def update_item(item_id: str, patch: dict) -> dict | None:
    if "name" in patch and isinstance(patch["name"], str):
        patch["name"] = patch["name"].strip()
    return _coll.find_one_and_update(
        {"item_id": item_id}, {"$set": patch},
        return_document=ReturnDocument.AFTER,
        projection={"_id": 0},
    )

def delete_item(item_id: str) -> int:
    return _coll.delete_one({"item_id": item_id}).deleted_count

def list_items(limit: int = 50) -> list[dict]:
    return list(_coll.find({}, {"_id": 0}).limit(limit))
