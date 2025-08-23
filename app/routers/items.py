"""Router for item endpoints."""
from typing import List

from fastapi import APIRouter, HTTPException

from ..models import Item, ItemCreate
from ..services.item_service import item_service

router = APIRouter(prefix="/items", tags=["items"])


@router.post("/", response_model=Item)
async def create_item(item: ItemCreate, owner_id: int = 1):
    """Create a new item."""
    return item_service.create_item(item, owner_id)


@router.get("/", response_model=List[Item])
async def read_items(skip: int = 0, limit: int = 100):
    """Get all items."""
    return item_service.get_items(skip=skip, limit=limit)


@router.get("/{item_id}", response_model=Item)
async def read_item(item_id: int):
    """Get an item by ID."""
    item = item_service.get_item_by_id(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/{item_id}", response_model=Item)
async def update_item(item_id: int, item: ItemCreate):
    """Update an item."""
    updated_item = item_service.update_item(item_id, item)
    if updated_item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated_item


@router.delete("/{item_id}")
async def delete_item(item_id: int):
    """Delete an item."""
    if not item_service.delete_item(item_id):
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted successfully"}
