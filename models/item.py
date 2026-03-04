import datetime
from enum import Enum

from sqlalchemy import Column, Integer, String, DateTime, Numeric, Enum as SQLAEnum

from models import Base


class ItemStatus(str, Enum):
    available = "available"
    sold_out = "sold_out"
    coming_soon = "coming_soon"


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, index=False)
    price = Column(Numeric(10, 2))
    status = Column(SQLAEnum(ItemStatus, create_type=True), default=ItemStatus.available, nullable=False)

    updated = Column(
        DateTime(timezone=True),
        default=datetime.datetime.now(datetime.timezone.utc),
        onupdate=datetime.datetime.now(datetime.timezone.utc))
    created = Column(
        DateTime(timezone=True),
        default=datetime.datetime.now(datetime.timezone.utc)
    )
