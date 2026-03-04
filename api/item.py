from typing import List

from fastapi import APIRouter, Depends

from schemas import ItemRead, ItemUpdate, ItemCreate
from services.item import ItemService, get_item_service

router = APIRouter()


@router.get("/items/{item_id}", response_model=ItemRead)
async def read_item(item_id: int, service: ItemService = Depends(get_item_service)):
    return await service.get_by_id(item_id)


@router.get("/items/", response_model=List[ItemRead])
async def read_items(service: ItemService = Depends(get_item_service)):
    return await service.get_all()


@router.put("/items/{item_id}", response_model=ItemRead)
async def update_item(item_id: int, item: ItemUpdate, service: ItemService = Depends(get_item_service)):
    return await service.update(item_id, item)


@router.post("/items/", response_model=ItemRead)
async def create_item(item: ItemCreate, service: ItemService = Depends(get_item_service)):
    return await service.create(item)


@router.post("/items/bulk/", response_model=List[ItemRead])
async def create_item_many(items: List[ItemCreate], service: ItemService = Depends(get_item_service)):
    return await service.create_many(items)
