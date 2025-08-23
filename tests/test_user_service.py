"""Test user service."""
import pytest
from app.services.user_service import UserService
from app.models import UserCreate


@pytest.fixture
def user_service():
    """User service fixture."""
    return UserService()


def test_create_user(user_service):
    """Test creating a user."""
    user_data = UserCreate(
        username="testuser",
        email="test@example.com",
        password="testpassword"
    )
    user = user_service.create_user(user_data)
    
    assert user.id == 1
    assert user.username == "testuser"
    assert user.email == "test@example.com"


def test_get_users(user_service):
    """Test getting users."""
    # Create some users
    user1 = UserCreate(username="user1", email="user1@example.com", password="pass")
    user2 = UserCreate(username="user2", email="user2@example.com", password="pass")
    
    user_service.create_user(user1)
    user_service.create_user(user2)
    
    users = user_service.get_users()
    assert len(users) == 2
    assert users[0].username == "user1"
    assert users[1].username == "user2"


def test_get_user_by_id(user_service):
    """Test getting user by ID."""
    user_data = UserCreate(
        username="testuser",
        email="test@example.com", 
        password="testpassword"
    )
    created_user = user_service.create_user(user_data)
    
    retrieved_user = user_service.get_user_by_id(created_user.id)
    assert retrieved_user is not None
    assert retrieved_user.username == "testuser"
    
    # Test non-existent user
    non_existent_user = user_service.get_user_by_id(999)
    assert non_existent_user is None


def test_delete_user(user_service):
    """Test deleting a user."""
    user_data = UserCreate(
        username="testuser",
        email="test@example.com",
        password="testpassword"
    )
    created_user = user_service.create_user(user_data)
    
    # Delete existing user
    result = user_service.delete_user(created_user.id)
    assert result is True
    
    # Verify user is deleted
    deleted_user = user_service.get_user_by_id(created_user.id)
    assert deleted_user is None
    
    # Try to delete non-existent user
    result = user_service.delete_user(999)
    assert result is False


def test_user_exists(user_service):
    """Test checking if user exists."""
    user_data = UserCreate(
        username="testuser",
        email="test@example.com",
        password="testpassword"
    )
    created_user = user_service.create_user(user_data)
    
    assert user_service.user_exists(created_user.id) is True
    assert user_service.user_exists(999) is False
