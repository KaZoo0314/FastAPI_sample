"""Router for user endpoints."""
from fastapi import APIRouter, HTTPException
from ..models import User, UserCreate
from ..services.user_service import user_service
from typing import List

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=User)
async def create_user(user: UserCreate):
    """Create a new user."""
    return user_service.create_user(user)


@router.get("/", response_model=List[User])
async def read_users(skip: int = 0, limit: int = 100):
    """Get all users."""
    return user_service.get_users(skip=skip, limit=limit)


@router.get("/{user_id}", response_model=User)
async def read_user(user_id: int):
    """Get a user by ID."""
    user = user_service.get_user_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}")
async def delete_user(user_id: int):
    """Delete a user."""
    if not user_service.delete_user(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
