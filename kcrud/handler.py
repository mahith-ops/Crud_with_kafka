from typing import Any
from models.crud import Envelope, CrudType
from models.item import Item
from service import item_service as svc

def handle(envelope: Envelope) -> dict[str, Any]:
    if envelope.entity != "item":
        return {"status": "ignored", "reason": "unknown entity"}

    t, k, p = envelope.type, envelope.key, envelope.payload

    if t == CrudType.create:
        item = Item(**p)  # validation
        item_id = svc.create_item(item.model_dump())
        return {"status": "ok", "op": "create", "item_id": item_id}

    if t == CrudType.read and k:
        return {"status": "ok", "op": "read", "data": svc.read_item(k)}

    if t == CrudType.update and k:
        return {"status": "ok", "op": "update", "data": svc.update_item(k, p or {})}

    if t == CrudType.delete and k:
        return {"status": "ok", "op": "delete", "deleted": svc.delete_item(k)}

    return {"status": "error", "reason": "invalid envelope"}
