"""Test item endpoints."""


def test_create_item(client):
    """Test creating an item."""
    item_data = {
        "title": "Test Item",
        "description": "This is a test item"
    }
    response = client.post("/api/v1/items/", json=item_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Item"
    assert data["description"] == "This is a test item"
    assert "id" in data


def test_read_items(client):
    """Test reading items."""
    response = client.get("/api/v1/items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_read_item(client):
    """Test reading a specific item."""
    # まずアイテムを作成
    item_data = {
        "title": "Test Item 2",
        "description": "This is another test item"
    }
    create_response = client.post("/api/v1/items/", json=item_data)
    item_id = create_response.json()["id"]
    
    # アイテムを読み込み
    response = client.get(f"/api/v1/items/{item_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Item 2"


def test_update_item(client):
    """Test updating an item."""
    # まずアイテムを作成
    item_data = {
        "title": "Original Title",
        "description": "Original description"
    }
    create_response = client.post("/api/v1/items/", json=item_data)
    item_id = create_response.json()["id"]
    
    # アイテムを更新
    update_data = {
        "title": "Updated Title",
        "description": "Updated description"
    }
    response = client.put(f"/api/v1/items/{item_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated description"


def test_delete_item(client):
    """Test deleting an item."""
    # まずアイテムを作成
    item_data = {
        "title": "To Be Deleted",
        "description": "This will be deleted"
    }
    create_response = client.post("/api/v1/items/", json=item_data)
    item_id = create_response.json()["id"]
    
    # アイテムを削除
    response = client.delete(f"/api/v1/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["message"] == "Item deleted successfully"
    
    # 削除されたことを確認
    get_response = client.get(f"/api/v1/items/{item_id}")
    assert get_response.status_code == 404
