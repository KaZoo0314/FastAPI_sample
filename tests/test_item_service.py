"""Test item service."""
import pytest
from app.services.item_service import ItemService
from app.models import ItemCreate


@pytest.fixture
def item_service():
    """Item service fixture."""
    return ItemService()


def test_create_item(item_service):
    """Test creating an item."""
    item_data = ItemCreate(
        title="Test Item",
        description="This is a test item"
    )
    item = item_service.create_item(item_data)
    
    assert item.id == 1
    assert item.title == "Test Item"
    assert item.description == "This is a test item"
    assert item.owner_id == 1


def test_get_items(item_service):
    """Test getting items."""
    # Create some items
    item1 = ItemCreate(title="Item 1", description="First item")
    item2 = ItemCreate(title="Item 2", description="Second item")
    
    item_service.create_item(item1)
    item_service.create_item(item2)
    
    items = item_service.get_items()
    assert len(items) == 2
    assert items[0].title == "Item 1"
    assert items[1].title == "Item 2"


def test_get_item_by_id(item_service):
    """Test getting item by ID."""
    item_data = ItemCreate(
        title="Test Item",
        description="This is a test item"
    )
    created_item = item_service.create_item(item_data)
    
    retrieved_item = item_service.get_item_by_id(created_item.id)
    assert retrieved_item is not None
    assert retrieved_item.title == "Test Item"
    
    # Test non-existent item
    non_existent_item = item_service.get_item_by_id(999)
    assert non_existent_item is None


def test_update_item(item_service):
    """Test updating an item."""
    item_data = ItemCreate(
        title="Original Title",
        description="Original description"
    )
    created_item = item_service.create_item(item_data)
    
    # Update the item
    update_data = ItemCreate(
        title="Updated Title",
        description="Updated description"
    )
    updated_item = item_service.update_item(created_item.id, update_data)
    
    assert updated_item is not None
    assert updated_item.title == "Updated Title"
    assert updated_item.description == "Updated description"
    assert updated_item.owner_id == created_item.owner_id
    
    # Try to update non-existent item
    result = item_service.update_item(999, update_data)
    assert result is None


def test_delete_item(item_service):
    """Test deleting an item."""
    item_data = ItemCreate(
        title="Test Item",
        description="This will be deleted"
    )
    created_item = item_service.create_item(item_data)
    
    # Delete existing item
    result = item_service.delete_item(created_item.id)
    assert result is True
    
    # Verify item is deleted
    deleted_item = item_service.get_item_by_id(created_item.id)
    assert deleted_item is None
    
    # Try to delete non-existent item
    result = item_service.delete_item(999)
    assert result is False


def test_item_exists(item_service):
    """Test checking if item exists."""
    item_data = ItemCreate(
        title="Test Item",
        description="This is a test item"
    )
    created_item = item_service.create_item(item_data)
    
    assert item_service.item_exists(created_item.id) is True
    assert item_service.item_exists(999) is False
