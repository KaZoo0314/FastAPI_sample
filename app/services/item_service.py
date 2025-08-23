"""Item service layer."""
from typing import List, Optional
from ..models import Item, ItemCreate


class ItemService:
    """Item business logic service."""
    
    def __init__(self):
        """Initialize item service."""
        self._items_db = {}
        self._item_counter = 1
    
    def create_item(self, item_data: ItemCreate, owner_id: int = 1) -> Item:
        """Create a new item.
        
        Args:
            item_data: Item creation data
            owner_id: ID of the item owner
            
        Returns:
            Created item
        """
        new_item = Item(
            id=self._item_counter,
            title=item_data.title,
            description=item_data.description,
            owner_id=owner_id
        )
        self._items_db[self._item_counter] = new_item
        self._item_counter += 1
        return new_item
    
    def get_items(self, skip: int = 0, limit: int = 100) -> List[Item]:
        """Get all items with pagination.
        
        Args:
            skip: Number of items to skip
            limit: Maximum number of items to return
            
        Returns:
            List of items
        """
        items_list = list(self._items_db.values())[skip : skip + limit]
        return items_list
    
    def get_item_by_id(self, item_id: int) -> Optional[Item]:
        """Get an item by ID.
        
        Args:
            item_id: Item ID
            
        Returns:
            Item if found, None otherwise
        """
        return self._items_db.get(item_id)
    
    def update_item(self, item_id: int, item_data: ItemCreate) -> Optional[Item]:
        """Update an item.
        
        Args:
            item_id: Item ID
            item_data: Updated item data
            
        Returns:
            Updated item if found, None otherwise
        """
        if item_id not in self._items_db:
            return None
        
        existing_item = self._items_db[item_id]
        updated_item = Item(
            id=item_id,
            title=item_data.title,
            description=item_data.description,
            owner_id=existing_item.owner_id
        )
        self._items_db[item_id] = updated_item
        return updated_item
    
    def delete_item(self, item_id: int) -> bool:
        """Delete an item.
        
        Args:
            item_id: Item ID
            
        Returns:
            True if item was deleted, False if not found
        """
        if item_id in self._items_db:
            del self._items_db[item_id]
            return True
        return False
    
    def item_exists(self, item_id: int) -> bool:
        """Check if item exists.
        
        Args:
            item_id: Item ID
            
        Returns:
            True if item exists, False otherwise
        """
        return item_id in self._items_db


# グローバルインスタンス（本来はDIコンテナを使用）
item_service = ItemService()
