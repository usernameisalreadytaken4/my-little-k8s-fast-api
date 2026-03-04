import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict

from models import ItemStatus


class ItemCreate(BaseModel):
    name: str
    description: str
    price: Decimal


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Decimal


class ItemRead(BaseModel):
    id: int
    name: str
    description: str
    price: Decimal
    status: ItemStatus
    created: datetime.datetime
    updated: datetime.datetime

    model_config = ConfigDict(from_attributes=True)
