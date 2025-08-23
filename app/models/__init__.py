"""Pydantic models for the API."""
from pydantic import BaseModel
from typing import Optional


class UserBase(BaseModel):
    """Base user model."""
    username: str
    email: str


class UserCreate(UserBase):
    """User creation model."""
    password: str


class User(UserBase):
    """User response model."""
    id: int

    class Config:
        from_attributes = True


class ItemBase(BaseModel):
    """Base item model."""
    title: str
    description: Optional[str] = None


class ItemCreate(ItemBase):
    """Item creation model."""
    pass


class Item(ItemBase):
    """Item response model."""
    id: int
    owner_id: int

    class Config:
        from_attributes = True
