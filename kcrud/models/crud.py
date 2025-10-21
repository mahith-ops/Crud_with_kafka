from enum import Enum
from pydantic import BaseModel
from typing import Any, Optional
from datetime import datetime

class CrudType(str, Enum):
    create = "create"
    read   = "read"
    update = "update"
    delete = "delete"

class Envelope(BaseModel):
    type: CrudType
    entity: str            # "item"
    key: Optional[str] = None
    payload: Optional[Any] = None
    ts: datetime = datetime.utcnow()
