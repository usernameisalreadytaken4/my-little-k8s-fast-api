from fastapi import Depends, HTTPException

from repositories import get_item_repository


class ItemService:

    def __init__(self, repo):
        self.repo = repo

    async def create(self, data):
        return await self.repo.create(data)

    async def create_many(self, data):
        return await self.repo.create_many(data)

    async def get_by_id(self, item_id):
        item = await self.repo.get_by_id(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="item not found")
        return item

    async def get_all(self):
        return await self.repo.get_all()

    async def update(self, item_id, item_data):
        updated_item = await self.repo.update(item_id, item_data)
        if not updated_item:
            raise HTTPException(status_code=404, detail="item not found")
        return updated_item


def get_item_service(repo=Depends(get_item_repository)):
    return ItemService(repo)
