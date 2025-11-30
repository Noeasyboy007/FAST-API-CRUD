from fastapi import APIRouter, status
from app.models.user_model import User
from app.controller.user_controller import (
    get_all_users,
    create_new_user,
    update_existing_user,
    delete_existing_user,
)

router = APIRouter()


@router.get("/users", status_code=status.HTTP_200_OK)
def get_users():
    """Get all users"""
    return get_all_users()


@router.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: User):
    """Create a new user with email validation"""
    return create_new_user(user)


@router.put("/users/{user_id}", status_code=status.HTTP_200_OK)
def update_user(user_id: str, user: User):
    """Update an existing user"""
    return update_existing_user(user_id, user)


@router.delete("/users/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: str):
    """Delete an existing user"""
    return delete_existing_user(user_id)
