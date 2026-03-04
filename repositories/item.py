from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from models import Item


class ItemRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, item_data):
        item = Item(**item_data.dict())
        self.session.add(item)
        await self.session.commit()
        await self.session.refresh(item)
        return item

    async def create_many(self, item_data):
        items = [Item(name=i.name, description=i.description) for i in item_data]
        async with self.session.begin():
            for item in items:
                self.session.add(item)

        for item in items:
            await self.session.refresh(item)
        return items

    async def get_by_id(self, item_id):
        result = await self.session.execute(select(Item).where(Item.id == item_id))
        return result.scalar_one_or_none()

    async def get_all(self):
        result = await self.session.execute(select(Item))
        return result.scalars().all()

    async def update(self, item_id: int, item_data):
        existed_item = await self.get_by_id(item_id)
        if not existed_item:
            return None
        for key, value in item_data.dict(exclude_unset=True, exclude_none=True).items():
            setattr(existed_item, key, value)
        await self.session.commit()
        await self.session.refresh(existed_item)
        return existed_item


def get_item_repository(session=Depends(get_db)):
    return ItemRepository(session)
