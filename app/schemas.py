from pydantic import BaseModel
from typing import Optional

class ItemBase(BaseModel):
    title: str
    description: str | None = None

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: int

    class Config:
        from_attributes = True

class ItemUpdate(BaseModel):
    # Fields from ItemCreate can be made optional for updates
    title: Optional[str] = None
    description: Optional[str] = None