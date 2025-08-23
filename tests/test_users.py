"""Test user endpoints."""


def test_create_user(client):
    """Test creating a user."""
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword"
    }
    response = client.post("/api/v1/users/", json=user_data)
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_read_users(client):
    """Test reading users."""
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_read_user(client):
    """Test reading a specific user."""
    # まずユーザーを作成
    user_data = {
        "username": "testuser2",
        "email": "test2@example.com",
        "password": "testpassword"
    }
    create_response = client.post("/api/v1/users/", json=user_data)
    user_id = create_response.json()["id"]
    
    # ユーザーを読み込み
    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser2"


def test_read_nonexistent_user(client):
    """Test reading a nonexistent user."""
    response = client.get("/api/v1/users/999")
    assert response.status_code == 404
