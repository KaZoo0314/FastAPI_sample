"""User service layer."""
from typing import List, Optional
from ..models import User, UserCreate


class UserService:
    """User business logic service."""
    
    def __init__(self):
        """Initialize user service."""
        self._users_db = {}
        self._user_counter = 1
    
    def create_user(self, user_data: UserCreate) -> User:
        """Create a new user.
        
        Args:
            user_data: User creation data
            
        Returns:
            Created user
        """
        new_user = User(
            id=self._user_counter,
            username=user_data.username,
            email=user_data.email
        )
        self._users_db[self._user_counter] = new_user
        self._user_counter += 1
        return new_user
    
    def get_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all users with pagination.
        
        Args:
            skip: Number of users to skip
            limit: Maximum number of users to return
            
        Returns:
            List of users
        """
        users_list = list(self._users_db.values())[skip : skip + limit]
        return users_list
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """Get a user by ID.
        
        Args:
            user_id: User ID
            
        Returns:
            User if found, None otherwise
        """
        return self._users_db.get(user_id)
    
    def delete_user(self, user_id: int) -> bool:
        """Delete a user.
        
        Args:
            user_id: User ID
            
        Returns:
            True if user was deleted, False if not found
        """
        if user_id in self._users_db:
            del self._users_db[user_id]
            return True
        return False
    
    def user_exists(self, user_id: int) -> bool:
        """Check if user exists.
        
        Args:
            user_id: User ID
            
        Returns:
            True if user exists, False otherwise
        """
        return user_id in self._users_db


# グローバルインスタンス（本来はDIコンテナを使用）
user_service = UserService()
