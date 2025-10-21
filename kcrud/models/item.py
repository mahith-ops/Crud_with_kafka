from pydantic import BaseModel, Field
from typing import Optional

class Item(BaseModel):
    item_id: str = Field(..., description="Unique ID")
    name: str
    price: float
    quantity: int
    description: Optional[str] = None
